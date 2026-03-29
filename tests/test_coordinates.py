import pytest

from ci_case_study.coordinates import angular_separation_deg, filter_sources_in_cone # import both functions from coordinates.py

# existing unit tests
def test_angular_separation_is_zero_for_identical_positions() -> None:
    assert angular_separation_deg(150.0, 2.0, 150.0, 2.0) == 0.0


def test_angular_separation_matches_one_degree_on_equator() -> None:
    separation = angular_separation_deg(10.0, 0.0, 11.0, 0.0)
    assert separation == pytest.approx(1.0)

# new unit test for Case Study 2.2
def test_filter_sources_in_cone_ra_wrap_around() -> None:
    """Tests that the cone search correctly handles the coordinate pole where RA = 0 and 360"""

    # define center point right on boundary (RA,DEC) = (0.0,0.0)
    center_ra,center_dec = 0.0,0.0
    radius = 1.0 # define cone with 1 degree radius, so the cone region is RA in [359.0, 1.0]
    # ^ for boundary, square brackets because of <= in `if separation <= radius_deg: matches.append(source)` in filter_sources_in_cone

    # define 3 mock sources at DEC = 0.0 and varying RA to test:
    # each source has structure {"id":name, "ra":ra, "dec":dec}
    # 1. safely inside the cone at RA = 0.5
    # 2. at the wrap around side of the boundary at RA = 359.0, this is the meaningful test of the coordinate pole
    # 3. outside the boundary to the right at RA = 1.01
    # 4. outside the boundary to the left at RA = 358.9
    mock_sources = [
        {"id":"safely_inside" ,"ra":0.5 ,"dec":0.0},
        {"id":"wrap_around_left_inside" ,"ra":359.0 ,"dec":0.0},
        {"id":"outside_right" ,"ra":1.01 ,"dec":0.0},
        {"id":"outside_left" ,"ra":358.9 ,"dec":0.0}
    ]

    # run filter
    results = filter_sources_in_cone(sources = mock_sources,
                                     center_ra = center_ra,
                                     center_dec = center_dec,
                                     radius_deg = radius)
    
    # extract IDs that were returned, so the sources that are expected to be inside the cone
    result_ids = [] # store IDs of sources here
    for src in results:
        result_ids.append(src["id"])

    # check expected results
    assert "safely_inside" in result_ids, "safely_inside was outside"
    assert "wrap_around_left_inside" in result_ids, "wrap_around_left_inside was outside"
    assert "outside_right" not in result_ids, "outside_right was inside"
    assert "outside_left" not in result_ids, "outside_left was inside"