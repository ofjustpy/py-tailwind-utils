import pytest

from py_tailwind_utils import bg, encode_twstr, primary, tstr


def test_encode_primary_shade():
    classes = tstr(bg / primary / 50)
    (tag,) = encode_twstr(classes)

    assert tag.denom.numor is primary
    assert tstr(tag) == classes


@pytest.mark.parametrize(
    "classes",
    [
        "text-secondary-700 ring-offset-tertiary-300",
        "hover:bg-success-500/50 focus:text-warning-100",
        "bg-surface-50 text-error-600 border-blue-500",
        "bg-primary text-white p-primary",
    ],
)
def test_skui_color_round_trip(classes):
    assert tstr(*encode_twstr(classes)).strip() == classes
