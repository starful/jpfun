"""Permanent (301) redirects for item slugs that were merged or retired.

Keys and values are base ids (without the _en/_ko suffix); the language
suffix of the request is kept. Archived source files: content_archive/.
"""

ITEM_REDIRECTS: dict[str, str] = {
    "camp_pending_01": "fuji_motosu_camp",
    "camp_pending_02": "lake_shoji_campground",
    "camp_pending_05": "tateshina_lake_camp",
    "ski_pending_01": "hakuba_cortina",
    "ski_pending_02": "nozawa_onsen",
    "ski_pending_03": "myoko_suginohara",
    "ski_pending_04": "naeba_ski_resort",
    "ski_pending_05": "kandatsu_snow_resort",
    "ski_pending_07": "asahidake",
    "ski_pending_08": "sahoro",
    "surf_pending_01": "shonan_chigasaki",
    "surf_pending_03": "torami_beach",
}
