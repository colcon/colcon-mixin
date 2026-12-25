# Copyright 2026 colcon-mixin contributors
# Licensed under the Apache License, Version 2.0

from unittest.mock import patch

import colcon_mixin.mixin as mixin


@patch('colcon_mixin.mixin.mixins_by_verb', None)
@patch('colcon_mixin.mixin.get_additional_mixin_paths', return_value=[])
@patch('colcon_mixin.mixin.get_config_path')
def test_same_name_in_different_repositories(config, additional, tmp_path):
    config.return_value = tmp_path

    # Populate the on-disk layout used by `colcon mixin update`.
    # Create the later repository first, independently of lookup order.
    for name, content in (
        ('beta', 'build:\n  shared:\n    build-base: beta\n'),
        ('alpha', 'build:\n  shared:\n    merge-install: true\n'
                  '  unique:\n    build-base: alpha\n'),
    ):
        directory = tmp_path / 'mixin' / name
        directory.mkdir(parents=True)
        (directory / 'example.mixin').write_text(content)

    assert mixin.get_mixins()[('build',)] == {
        'shared': {'build-base': 'beta'},
        'unique': {'build-base': 'alpha'},
    }
