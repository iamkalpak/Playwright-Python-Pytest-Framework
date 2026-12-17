from __future__ import annotations
from typing import Dict, Any, Optional, Iterable, Tuple
import importlib
import inspect

SectionPayload = Dict[str, Dict[str, Any]]
BundleSpec = Dict[str, Tuple[str, str]]


def build_section_generic(
    section_config: dict,
    variant: str,
    overrides: Optional[Dict[str, Any]] = None,
) -> SectionPayload:
    """
    Generic Section Builder:
    - dynamically load Builder & Strategy classes
    - apply chosen strategy variant
    - apply overrides
    - return: {"Section Name": payload_dict}
    """
    section_name = section_config["section_name"]
    builder_module = section_config["builder_module"]
    builder_class = section_config["builder_class"]
    strategy_module = section_config["strategy_module"]

    # 1) Import Builder & Strategy modules
    bmod = importlib.import_module(builder_module)
    smod = importlib.import_module(strategy_module)

    try:
        BuilderCls = getattr(bmod, builder_class)
    except AttributeError:
        raise ImportError(
            f"Builder class '{builder_class}' not found in module '{builder_module}'"
        )

    try:
        StrategyCls = getattr(smod, variant)  # class name == variant string
    except AttributeError:
        raise ValueError(
            f"Unknown variant '{variant}' for section '{section_name}'. "
            f"Define class '{variant}' in '{strategy_module}' to use this variant."
        )

    # 2) Apply strategy to a fresh builder
    builder = BuilderCls()
    strategy = StrategyCls()

    if not hasattr(strategy, "build") or not callable(strategy.build):
        raise TypeError(
            f"Strategy class '{variant}' must implement a callable .build(builder) method"
        )

    # call strategy.build with only the builder; apply overrides afterwards
    payload = strategy.build(builder)

    # apply section-level overrides (overrides is a dict of field->value)
    if overrides:
        payload.update(overrides)

    if not isinstance(payload, dict):
        raise TypeError(
            f"{variant}.build() must return a dict, got {type(payload).__name__}"
        )

    # 4) Clean empty values + wrap with section name
    clean = {k: v for k, v in payload.items() if v not in (None, "", [], {})}
    return {section_name: clean}


def _normalize_spec_value(value) -> Tuple[str, Optional[str]]:
    """
    Normalize spec value to (builder_func_name, variant_key_or_None).

    Accepts:
        "build_general"                      -> ("build_general", None)
        ("build_general",)                   -> ("build_general", None)
        ("build_general", "VariantKey")      -> ("build_general", "VariantKey")
    """
    if isinstance(value, str):
        return value, None

    # ✅ Fixed: lowercase `tuple` for runtime isinstance check
    if isinstance(value, tuple):
        if len(value) == 1:
            return value[0], None
        if len(value) == 2:
            return value[0], value[1]
        raise TypeError(
            f"Invalid spec tuple length {len(value)}; expected 1 or 2: {value!r}"
        )

    raise TypeError(
        f"Invalid spec entry type {type(value).__name__}; expected str or tuple: {value!r}"
    )


def build_variant_generic(
    variant_name: str,
    *,
    only: Optional[Iterable[str]] = None,
    overrides: Optional[Dict[str, Dict[str, Any]]] = None,
    factory_file_reference,
) -> Dict[str, Dict[str, Any]]:
    """
    Build all sections for a given variant class name.

    Contract:
        - 'variant_name' MUST be a class defined in factory_file_reference.
        - The class MUST implement '.spec()' returning a dict mapping:
            section_name -> ("builder_func_name", "variant_key")
                         -> ("builder_func_name",)
                         -> "builder_func_name"
    """
    obj = factory_file_reference.get(variant_name)
    if obj is None:
        raise KeyError(
            f"Unknown variant class '{variant_name}'. "
            f"Expected a class with a '.spec()' method."
        )

    if not inspect.isclass(obj):
        raise TypeError(
            f"Variant '{variant_name}' is not a class. "
            f"This API requires a class with a '.spec()' method."
        )

    instance = obj()
    if not hasattr(instance, "spec") or not callable(instance.spec):
        raise AttributeError(
            f"Variant class '{variant_name}' must define a callable '.spec()' method."
        )

    spec = instance.spec()
    if not isinstance(spec, dict):
        raise TypeError(
            f"'{variant_name}.spec()' must return a dict (BundleSpec)."
        )

    # ✅ Fixed typo: .item() -> .items()
    if only is not None:
        only_set = set(only)
        spec = {section: pair for section, pair in spec.items() if section in only_set}

    result: Dict[str, Dict[str, Any]] = {}
    section_overrides = overrides or {}

    for expected_section, raw_value in spec.items():
        builder_func_name, variant_key = _normalize_spec_value(raw_value)

        builder_func = factory_file_reference.get(builder_func_name)
        if not callable(builder_func):
            raise RuntimeError(
                f"Builder function '{builder_func_name}' not found for section "
                f"'{expected_section}'. Ensure it is defined and callable."
            )

        kwargs = {"overrides": section_overrides.get(expected_section)}
        if variant_key is not None:
            kwargs["variant"] = variant_key

        section_payload_wrapped = builder_func(**kwargs)

        if not isinstance(section_payload_wrapped, dict) or len(section_payload_wrapped) != 1:
            raise TypeError(
                f"Section helper '{builder_func_name}' must return a single-key dict "
                f"like {{'{expected_section}': {{...}}}}"
            )

        returned_section, section_dict = next(iter(section_payload_wrapped.items()))
        if returned_section != expected_section:
            section_payload_wrapped = {expected_section: section_dict}

        result.update(section_payload_wrapped)

    return result