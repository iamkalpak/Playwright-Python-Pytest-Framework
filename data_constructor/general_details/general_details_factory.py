from data_constructor.general_details.general_details_strategy import (
    GeneralDetailsStrategy,
    InitialVesselVisit_General,
    NewVesselVisit_General,
)


class GeneralDetailsFactory:
    general_details_variants = {
        "general_details_initial": InitialVesselVisit_General,
        "general_details_new": NewVesselVisit_General,
    }

    @staticmethod
    def _remove_empty_values(data: dict) -> dict:
        return {k: v for k, v in data.items() if v not in ("", None, [], {})}

    @classmethod
    def build_general_details_dict(
        cls, general_details_type: str, general_details: dict = None
    ) -> dict:
        if general_details is None:
            general_details = {}

        variant_cls = cls.general_details_variants.get(general_details_type)
        if not variant_cls:
            raise ValueError(
                f"Unsupported general details variant type: {general_details_type}"
            )

        instance = variant_cls()
        if not isinstance(instance, GeneralDetailsStrategy):
            raise TypeError(
                f"The class {variant_cls.__name__} must extend GeneralDetailsStrategy"
            )

        raw = instance.build(general_details)
        return cls._remove_empty_values(raw)