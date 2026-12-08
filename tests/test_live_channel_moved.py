"""thelmic.live_channel is lom_bridge.channel: the old name still reaches the one bridge (tests live in lom-bridge)."""


def test_old_name_is_the_bridge():
    import lom_bridge.channel as ch
    import thelmic.live_channel as old
    from thelmic.live_channel import LANE_BULK, LANE_PRIORITY, LiveChannel

    assert old is ch
    assert LiveChannel is ch.LiveChannel and LANE_BULK == ch.LANE_BULK and LANE_PRIORITY == ch.LANE_PRIORITY


def test_thelmic_users_import():
    import thelmic.bridge  # noqa: F401
    import thelmic.sound_design.apply  # noqa: F401
