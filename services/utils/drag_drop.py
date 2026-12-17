# GRID     = "kendo-grid.planner-grid.drop-zone"
# CONTENT  = f"{GRID} div.k-grid-content"            # scrollable non-locked pane
# BODY     = CONTENT                                 # no table-class dependency
# LOCKED   = f"{GRID} div.k-grid-content-locked"
# HEADER   = f"{GRID} div.k-grid-header-wrap"
# PENDING  = "div.cdk-drop-list.pending-assigments__wrapper"
# CARD     = f"{PENDING} div.cdk-drag.pending-assigments__container"
# PLANNEDCARD = "pmis3-berth-plan-vessel-item"
#
# # fallback only – the real index is read from the header <th id="k-grid0-r0c<N>">
# BERTH_COL = {
#     "Berth 1": 3,  "Berth 2": 4,  "Berth 3": 5,  "Berth 4": 6,
#     "Berth 5": 7,  "Berth 5B": 8, "Berth 6": 9,  "Berth 7": 10,
#     "Berth 8": 11, "Berth 9": 12, "Berth 10": 13, "Berth 11": 14,
#     "Berth 16": 19, "Berth 23": 24, "Berth 24": 25, "Berth 25": 26,
# }
#
#
# # ============================================================ PENDING LIST
# def vessel_card(page, name, imo=None, eta=None):
#     # title node carries BOTH classes: item-label + item-title
#     loc = page.locator(
#         f"{CARD}:has("
#         f"h6.pending-assigments__item-label.pending-assigments__item-title"
#         f":text-is('{name}'))"
#     )
#     if imo:
#         # IMO sits in a bare <div> inside the first item-section
#         loc = loc.filter(
#             has=page.locator(
#                 f"div.pending-assigments__item-section > div:text-is('{imo}')"
#             )
#         )
#     if eta:
#         # ETA/ETD/LOA/Arr.Draft/Dep.Draft all use item-details + <b>,
#         # so the label text must be part of the match
#         loc = loc.filter(
#             has=page.locator(
#                 f"div.pending-assigments__item-details:has-text('ETA')"
#                 f":has(b:text-is('{eta}'))"
#             )
#         )
#     return loc.first
#
#
# def berth_plan_vessel(page, name, eta=None):
#     # title node has a SINGLE class here (no item-label + item-title pair)
#     loc = page.locator(
#         f"{PLANNEDCARD}:has(h6.berth-plan__header-label:text-is('{name}'))"
#     )
#     return loc.first
#
#
# def vessel_handle(card):
#     # no cdkDragHandle in the DOM -> the whole cdk-drag card is draggable.
#     # use the grip icon when it is hittable, otherwise drag the card itself.
#     grip = card.locator("div.pending-assigments__item-handle")
#     try:
#         if grip.count() and grip.first.bounding_box():
#             return grip.first
#     except Exception:
#         pass
#     return card
#
#
# # ============================================================ GRID HEADER
# def berth_header(page, berth):
#     # headers have NO aria-label; the name lives in div.planner__title > b
#     return page.locator(
#         f"{HEADER} th.column-header:has("
#         f"div.planner__title > b:text-is('{berth}'))"
#     ).first
#
#
# def bring_berth_into_view(page, berth):
#     th = berth_header(page, berth)
#     th.wait_for(state="attached")
#     # Kendo syncs the header FROM the content pane -> scroll the content pane
#     page.evaluate(
#         """([contentSel, headerSel, berth]) => {
#             const content = document.querySelector(contentSel);
#             const ths = document.querySelectorAll(headerSel + ' th.column-header');
#             let target = null;
#             for (const th of ths) {
#                 const b = th.querySelector('div.planner__title > b');
#                 if (b && b.textContent.trim() === berth) { target = th; break; }
#             }
#             if (!content || !target) return;
#             const left = target.offsetLeft
#                        - (content.clientWidth / 2)
#                        + (target.offsetWidth / 2);
#             content.scrollLeft = Math.max(0, left);
#         }""",
#         [CONTENT, HEADER, berth],
#     )
#     page.wait_for_timeout(400)   # let virtual columns render
#
#
# # ============================================================ GRID ROWS/CELLS
# def row_index_for_time(page, time_text):
#     """Time labels live in the locked left column (td.k-grid-cell-date).
#
#     Locked rows have NO data-kendo-grid-row-index - only
#     data-kendo-grid-item-index, which is the attribute shared with the
#     non-locked body rows (item-index 58 <-> row-index 61).
#     """
#     row = page.locator(
#         f"{LOCKED} tr.k-master-row:has("
#         f"td.k-grid-cell-date span:has-text('{time_text}'))"
#     ).first
#     row.wait_for(state="attached")
#     row.scroll_into_view_if_needed()
#     page.wait_for_timeout(200)
#     return row.get_attribute("data-kendo-grid-item-index")
#
#
# def berth_cell(page, berth, row_index=None):
#     # derive the live column index from the header id "k-grid0-r0c<N>";
#     # fall back to the static map if the header is not rendered
#     col = BERTH_COL.get(berth)
#     th_id = None
#     th = berth_header(page, berth)
#     if th.count():
#         th_id = th.get_attribute("id")
#     if th_id and "c" in th_id:
#         try:
#             col = int(th_id.rsplit("c", 1)[1])
#         except ValueError:
#             pass
#     assert col is not None, f"unknown berth column: {berth}"
#
#     if row_index is None:
#         return page.locator(
#             f'{BODY} tr.k-master-row '
#             f'td[data-kendo-grid-column-index="{col}"]'
#         ).first
#     # match on item-index (shared with the locked pane), NOT row-index
#     return page.locator(
#         f'{BODY} tr.k-master-row[data-kendo-grid-item-index="{row_index}"] '
#         f'td[data-kendo-grid-column-index="{col}"]'
#     ).first
#
#
# # ============================================================ DRAG
# def cdk_drag(page, source, target, steps=30, settle=150, recompute=True):
#     source.scroll_into_view_if_needed()
#     target.scroll_into_view_if_needed()
#     page.wait_for_timeout(200)
#
#     sb = source.bounding_box()
#     tb = target.bounding_box()
#     assert sb and tb, "source/target not visible - scroll or render issue"
#
#     # CENTRE of the elements; x+width / y+height is the outer border and
#     # misses completely on the 15px-high grid cells
#     sx, sy = sb["x"] + sb["width"] / 2, sb["y"] + sb["height"] / 2
#     tx, ty = tb["x"] + tb["width"] / 2, tb["y"] + tb["height"] / 2
#
#     page.mouse.move(sx, sy)
#     page.wait_for_timeout(100)
#     page.mouse.down()
#     # 1) break CDK's 5px drag-start threshold
#     page.mouse.move(sx + 10, sy + 10, steps=5)
#     page.wait_for_timeout(settle)
#     # 2) travel to the target in many small steps so CDK tracks the pointer
#     page.mouse.move(tx, ty, steps=steps)
#     page.wait_for_timeout(settle)
#
#     # 3) CDK auto-scrolls near edges -> target may have moved; re-aim (centre)
#     if recompute:
#         tb2 = target.bounding_box()
#         if tb2:
#             tx2 = tb2["x"] + 2
#             ty2 = tb2["y"] + 2
#             if abs(tx2 - tx) > 2 or abs(ty2 - ty) > 2:
#                 page.mouse.move(tx2, ty2, steps=8)
#                 page.wait_for_timeout(settle)
#                 tx, ty = tx2, ty2
#
#     # tiny jiggle so CDK emits a final enter event on the hovered cell
#     page.mouse.move(tx + 1, ty + 1, steps=2)
#     page.wait_for_timeout(settle)
#     page.mouse.up()
#
#
# # ============================================================ ACTION
# def assign_vessel_to_berth(page, vessel, berth, imo=None, eta=None, time_slot=None):
#     card = vessel_card(page, vessel, imo=imo, eta=eta)
#     card.wait_for(state="visible")
#
#     bring_berth_into_view(page, berth)
#     row_idx = row_index_for_time(page, time_slot) if time_slot else None
#     target = berth_cell(page, berth, row_idx)
#     target.wait_for(state="attached")
#
#     cdk_drag(page, vessel_handle(card), target)
#
#     # drag finished?
#     page.locator("div.cdk-drag-preview").wait_for(state="detached", timeout=5000)

GRID     = "kendo-grid.planner-grid.drop-zone"
CONTENT  = f"{GRID} div.k-grid-content"            # scrollable non-locked pane
BODY     = CONTENT                                 # no table-class dependency
LOCKED   = f"{GRID} div.k-grid-content-locked"
HEADER   = f"{GRID} div.k-grid-header-wrap"
PENDING  = "div.cdk-drop-list.pending-assigments__wrapper"
CARD     = f"{PENDING} div.cdk-drag.pending-assigments__container"
PLANNEDCARD = "pmis3-berth-plan-vessel-item"

# fallback only – the real index is read from the header <th id="k-grid0-r0c<N>">
# (indices re-checked against new HTML – unchanged)
BERTH_COL = {
    "Berth 1": 3,  "Berth 2": 4,  "Berth 3": 5,  "Berth 4": 6,
    "Berth 5": 7,  "Berth 5B": 8, "Berth 6": 9,  "Berth 7": 10,
    "Berth 8": 11, "Berth 9": 12, "Berth 10": 13, "Berth 11": 14,
    "Berth 16": 19, "Berth 23": 24, "Berth 24": 25, "Berth 25": 26,
}

TITLE = "h6.pending-assigments__item-label.pending-assigments__item-title"


# ============================================================ PENDING LIST
def vessel_card(page, name, imo=None, eta=None, date=None):   # >>> CHANGED: new `date` arg
    # >>> NEW: pending list is now grouped under several date headers
    #     <h6 class="pending-assigments__header">Friday, October 23, 2026</h6>
    #     cards are siblings that follow their header -> pick cards whose
    #     nearest preceding header matches `date`
    if date:
        base = page.locator(PENDING).locator(
            "xpath=./div[contains(concat(' ', normalize-space(@class), ' '),"
            " ' pending-assigments__container ')]"
            "[preceding-sibling::h6[contains(@class,'pending-assigments__header')][1]"
            f"[normalize-space()=\"{date}\"]]"
        )
    else:
        base = page.locator(CARD)

    # title node carries BOTH classes: item-label + item-title (unchanged)
    loc = base.filter(has=page.locator(f"{TITLE}:text-is('{name}')"))

    if imo:
        # IMO sits in a bare <div> inside the first item-section (unchanged)
        loc = loc.filter(
            has=page.locator(
                f"div.pending-assigments__item-section > div:text-is('{imo}')"
            )
        )
    if eta:
        # ETA/ETD/LOA/Arr.Draft/Dep.Draft all use item-details + <b> (unchanged)
        loc = loc.filter(
            has=page.locator(
                f"div.pending-assigments__item-details:has-text('ETA')"
                f":has(b:text-is('{eta}'))"
            )
        )
    return loc.first


def berth_plan_vessel(page, name, eta=None):
    # title node has a SINGLE class here (unchanged)
    loc = page.locator(
        f"{PLANNEDCARD}:has(h6.berth-plan__header-label:text-is('{name}'))"
    )
    # >>> NEW: `eta` was accepted but ignored before.
    #     New DOM: <div class="berth-plan__details-time"><p>ETA</p><b>10:20</b><p>25/10/2026</p>
    #     NOTE: very small (short-stay) cards may not render this block.
    if eta:
        loc = loc.filter(
            has=page.locator(f"div.berth-plan__details-time:has(b:text-is('{eta}'))")
        )
    return loc.first


def vessel_handle(card):
    # unchanged – grip still present: div.pending-assigments__item-handle
    grip = card.locator("div.pending-assigments__item-handle")
    try:
        if grip.count() and grip.first.bounding_box():
            return grip.first
    except Exception:
        pass
    return card


# ============================================================ GRID HEADER
def berth_header(page, berth):
    # >>> CHANGED: headers NOW HAVE aria-label="<berth>" on th.column-header.
    #     Row-1 <th> also carries aria-label but lacks .column-header -> excluded.
    #     Old <b>-text match kept as fallback (requires Playwright >= 1.33 for .or_).
    by_aria = page.locator(f'{HEADER} th.column-header[aria-label="{berth}"]')
    by_text = page.locator(
        f"{HEADER} th.column-header:has("
        f"div.planner__title > b:text-is('{berth}'))"
    )
    return by_aria.or_(by_text).first


def bring_berth_into_view(page, berth):
    th = berth_header(page, berth)
    th.wait_for(state="attached")
    # Kendo syncs the header FROM the content pane -> scroll the content pane
    page.evaluate(
        """([contentSel, headerSel, berth]) => {
            const content = document.querySelector(contentSel);
            // >>> CHANGED: try aria-label first (new DOM), then <b> text (old DOM)
            let target = document.querySelector(
                headerSel + ' th.column-header[aria-label="' + CSS.escape(berth) + '"]');
            if (!target) {
                for (const th of document.querySelectorAll(headerSel + ' th.column-header')) {
                    const b = th.querySelector('div.planner__title > b');
                    if (b && b.textContent.trim() === berth) { target = th; break; }
                }
            }
            if (!content || !target) return;
            const left = target.offsetLeft
                       - (content.clientWidth / 2)
                       + (target.offsetWidth / 2);
            content.scrollLeft = Math.max(0, left);
        }""",
        [CONTENT, HEADER, berth],
    )
    page.wait_for_timeout(400)   # let virtual columns render (viewport is narrower now)


# ============================================================ GRID ROWS/CELLS
def row_index_for_time(page, time_text):
    """Unchanged: locked rows still carry only data-kendo-grid-item-index,
    shared with body rows (body row-index = item-index + 3, e.g. 67 <-> 70)."""
    row = page.locator(
        f"{LOCKED} tr.k-master-row:has("
        f"td.k-grid-cell-date span:has-text('{time_text}'))"
    ).first
    row.wait_for(state="attached")
    row.scroll_into_view_if_needed()
    page.wait_for_timeout(200)
    return row.get_attribute("data-kendo-grid-item-index")


def berth_cell(page, berth, row_index=None):
    # unchanged – header id is still "k-grid0-r0c<N>"
    col = BERTH_COL.get(berth)
    th_id = None
    th = berth_header(page, berth)
    if th.count():
        th_id = th.get_attribute("id")
    if th_id and "c" in th_id:
        try:
            col = int(th_id.rsplit("c", 1)[1])
        except ValueError:
            pass
    assert col is not None, f"unknown berth column: {berth}"

    if row_index is None:
        return page.locator(
            f'{BODY} tr.k-master-row '
            f'td[data-kendo-grid-column-index="{col}"]'
        ).first
    return page.locator(
        f'{BODY} tr.k-master-row[data-kendo-grid-item-index="{row_index}"] '
        f'td[data-kendo-grid-column-index="{col}"]'
    ).first


# ============================================================ DRAG
def cdk_drag(page, source, target, steps=30, settle=150, recompute=True):
    source.scroll_into_view_if_needed()
    target.scroll_into_view_if_needed()
    page.wait_for_timeout(200)

    sb = source.bounding_box()
    tb = target.bounding_box()
    assert sb and tb, "source/target not visible - scroll or render issue"

    # CENTRE of the elements – grid rows are now only 16px high   # >>> CHANGED (comment)
    sx, sy = sb["x"] + sb["width"] / 2, sb["y"] + sb["height"] / 2
    tx, ty = tb["x"] + tb["width"] / 2, tb["y"] + tb["height"] / 2

    page.mouse.move(sx, sy)
    page.wait_for_timeout(100)
    page.mouse.down()
    page.mouse.move(sx + 10, sy + 10, steps=5)       # break CDK 5px threshold
    page.wait_for_timeout(settle)
    page.mouse.move(tx, ty, steps=steps)
    page.wait_for_timeout(settle)

    if recompute:
        tb2 = target.bounding_box()
        if tb2:
            # >>> CHANGED: re-aim at the CENTRE (was x+2 / y+2 = corner, which
            #     sits on the border of a 16px row and can hit the neighbour cell)
            tx2 = tb2["x"] + 2
            ty2 = tb2["y"] + 2
            if abs(tx2 - tx) > 2 or abs(ty2 - ty) > 2:
                page.mouse.move(tx2, ty2, steps=8)
                page.wait_for_timeout(settle)
                tx, ty = tx2, ty2

    page.mouse.move(tx + 1, ty + 1, steps=2)
    page.wait_for_timeout(settle)
    page.mouse.up()


# ============================================================ ACTION
def assign_vessel_to_berth(page, vessel, berth, imo=None, eta=None,
                           time_slot=None, date=None):          # >>> CHANGED: `date` arg
    card = vessel_card(page, vessel, imo=imo, eta=eta, date=date)   # >>> CHANGED
    card.wait_for(state="visible")

    bring_berth_into_view(page, berth)
    row_idx = row_index_for_time(page, time_slot) if time_slot else None
    target = berth_cell(page, berth, row_idx)
    target.wait_for(state="attached")

    cdk_drag(page, vessel_handle(card), target)

    page.locator("div.cdk-drag-preview").wait_for(state="detached", timeout=5000)