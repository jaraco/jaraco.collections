import re

import pytest

from jaraco import collections


class AlwaysStringKeysDict(collections.KeyTransformingDict):
    """
    An implementation of a KeyTransformingDict subclass that always converts
    the keys to strings.
    """

    @staticmethod
    def transform_key(key):
        return str(key)


def test_always_lower_keys_dict():
    """
    Tests AlwaysLowerKeysDict to ensure KeyTransformingDict works.
    """
    d = AlwaysStringKeysDict()
    d['farther'] = 'closer'
    d['Lasting'] = 'fleeting'
    d[3] = 'three'
    d[{'a': 1}] = 'a is one'
    assert all(isinstance(key, str) for key in d)
    assert "{'a': 1}" in d
    assert 3 in d
    assert d[3] == d['3'] == 'three'


@pytest.mark.parametrize(
    ('pattern', 'matched', 'unmatched'),
    [
        (r'value\d+', 'value1', b'value1'),
        (rb'value\d+', b'value1', 'value1'),
    ],
)
def test_regex_projection_and_mask_of_mixed_keys(pattern, matched, unmatched):
    values = {3: 'number', matched: 'match', unmatched: 'other key type'}
    proj = collections.Projection(re.compile(pattern), values)
    mask = collections.Mask(re.compile(pattern), values)

    assert dict(proj) == {matched: 'match'}
    assert dict(mask) == {3: 'number', unmatched: 'other key type'}
    with pytest.raises(KeyError):
        proj[3]
    assert mask[3] == 'number'
