###====================================================
### Blue Living Right
## NOTE: Basic materials from https://unsplash.com/photos/teal-living-room-with-striped-sofa-and-orange-armchair-vUN8Hl7AarY
# The homepage of Clay banks' unsplash website: https://unsplash.com/@claybanks
# Thanks Clay Banks, his pictures are very nice.
###====================================================

###START: IMAGE DEFINITIONS
image submod_blue_livingroom_right_day = "mod_assets/location/Blue Livingroom(right)/blr.png"
image submod_blue_livingroom_right_rain = "mod_assets/location/Blue Livingroom(right)/blr_rain.png"
image submod_blue_livingroom_right_overcast = "mod_assets/location/Blue Livingroom(right)/blr_overcast.png"
image submod_blue_livingroom_right_snow = "mod_assets/location/Blue Livingroom(right)/blr_snow.png"

#Night images
image submod_blue_livingroom_right_night = "mod_assets/location/Blue Livingroom(right)/blr-n.png"
image submod_blue_livingroom_right_rain_night = "mod_assets/location/Blue Livingroom(right)/blr_rain-n.png"
image submod_blue_livingroom_right_overcast_night = "mod_assets/location/Blue Livingroom(right)/blr_overcast-n.png"
image submod_blue_livingroom_right_snow_night = "mod_assets/location/Blue Livingroom(right)/blr_snow-n.png"

#Sunset images
image submod_blue_livingroom_right_ss = "mod_assets/location/Blue Livingroom(right)/blr-ss.png"
image submod_blue_livingroom_right_rain_ss = "mod_assets/location/Blue Livingroom(right)/blr_rain-ss.png"
image submod_blue_livingroom_right_overcast_ss = "mod_assets/location/Blue Livingroom(right)/blr_overcast-ss.png"
image submod_blue_livingroom_right_snow_ss = "mod_assets/location/Blue Livingroom(right)/blr_snow-ss.png"


init -1 python:
    submod_blue_livingroom_right = MASFilterableBackground(
        # ID
        "submod_blue_livingroom_right",
        "Blue Livingroom - Right",

        # mapping of filters to MASWeatherMaps
        MASFilterWeatherMap(
            day=MASWeatherMap({
                store.mas_weather.PRECIP_TYPE_DEF: "submod_blue_livingroom_right_day",
                store.mas_weather.PRECIP_TYPE_RAIN: "submod_blue_livingroom_right_rain",
                store.mas_weather.PRECIP_TYPE_OVERCAST: "submod_blue_livingroom_right_overcast",
                store.mas_weather.PRECIP_TYPE_SNOW: "submod_blue_livingroom_right_snow",
            }),
            night=MASWeatherMap({
                store.mas_weather.PRECIP_TYPE_DEF: "submod_blue_livingroom_right_night",
                store.mas_weather.PRECIP_TYPE_RAIN: "submod_blue_livingroom_right_rain_night",
                store.mas_weather.PRECIP_TYPE_OVERCAST: "submod_blue_livingroom_right_overcast_night",
                store.mas_weather.PRECIP_TYPE_SNOW: "submod_blue_livingroom_right_snow_night",
            }),
            sunset=MASWeatherMap({
                store.mas_weather.PRECIP_TYPE_DEF: "submod_blue_livingroom_right_ss",
                store.mas_weather.PRECIP_TYPE_RAIN: "submod_blue_livingroom_right_rain_ss",
                store.mas_weather.PRECIP_TYPE_OVERCAST: "submod_blue_livingroom_right_overcast_ss",
                store.mas_weather.PRECIP_TYPE_SNOW: "submod_blue_livingroom_right_snow_ss",
            }),
        ),

        #NOTE: YOU DO NOT NEED TO TOUCH THIS
        MASBackgroundFilterManager(
            MASBackgroundFilterChunk(
                False,
                None,
                MASBackgroundFilterSlice.cachecreate(
                    store.mas_sprites.FLT_NIGHT,
                    60
                )
            ),
            MASBackgroundFilterChunk(
                True,
                None,
                MASBackgroundFilterSlice.cachecreate(
                    store.mas_sprites.FLT_SUNSET,
                    60,
                    30*60,
                    10,
                ),
                MASBackgroundFilterSlice.cachecreate(
                    store.mas_sprites.FLT_DAY,
                    60
                ),
                MASBackgroundFilterSlice.cachecreate(
                    store.mas_sprites.FLT_SUNSET,
                    60,
                    30*60,
                    10,
                ),
            ),
            MASBackgroundFilterChunk(
                False,
                None,
                MASBackgroundFilterSlice.cachecreate(
                    store.mas_sprites.FLT_NIGHT,
                    60
                )
            )
        ),

        #FOR BACKGROUND PROPERTIES (DON'T TOUCH "ENTRY_PP:/EXIT_PP:)
        disable_progressive=False,
        hide_masks=False,
        hide_calendar=True,
        unlocked=True,
        entry_pp=store.mas_background._blue_livingroom_right_entry,
        exit_pp=store.mas_background._blue_livingroom_right_exit,
        ex_props={"skip_outro": None}
    )


init -2 python in mas_background:
    def _blue_livingroom_right_entry(_old, **kwargs):
        """
        Entry programming point for blue_livingroom_right background
        """
        if kwargs.get("startup"):
            pass

        else:
            if not store.mas_inEVL("blue_livingroom_right_switch_dlg"):
                store.pushEvent("blue_livingroom_right_switch_dlg")

        store.monika_chr.tablechair.table = "BL"
        store.monika_chr.tablechair.chair = "BL"

    def _blue_livingroom_right_exit(_new, **kwargs):
        """
        Exit programming point for blue_livingroom_right background
        """
        #Lock islands greet to be sure
        store.mas_lockEVL("mas_monika_islands", "EVE")

        #COMMENT(#) IF NOT NEEDED
        store.monika_chr.tablechair.table = "def"
        store.monika_chr.tablechair.chair = "def"

        if _new == store.mas_background_def:
            store.pushEvent("return_switch_dlg")

label blue_livingroom_right_switch_dlg:
    python:
        switch_quip = renpy.substitute(renpy.random.choice([
            "The air here is pretty nice! Isn't it, [player]?",
            "The blue walls looks so great!",
            "I like this room...",
        ]))

    m 1hua "[switch_quip]"

    return

label return_switch_dlg:
    python:
        switch_quip = renpy.substitute(renpy.random.choice([
            "Still like the original room, [player]?",
            "Let's go again next time.",
        ]))

    m 1hua "[switch_quip]"
    return

