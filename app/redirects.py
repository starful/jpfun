"""Permanent (301) redirects for item slugs that were merged or retired.

Keys and values are base ids (without the _en/_ko suffix); the language
suffix of the request is kept. Archived source files: content_archive/.
"""

ITEM_REDIRECTS: dict[str, str] = {
    "camp_pending_02": "lake_shoji_campground",
    "camp_pending_05": "tateshina_lake_camp",
    "ski_pending_04": "naeba_ski_resort",
    "ski_pending_05": "kandatsu_snow_resort",
    "surf_pending_03": "torami_beach",
}
