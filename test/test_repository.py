# Copyright 2026 colcon-mixin contributors
# Licensed under the Apache License, Version 2.0

from io import BytesIO
from unittest.mock import patch
from urllib.error import URLError

from colcon_mixin.mixin.repository import load_url
import pytest


@pytest.mark.parametrize('wrapped', [False, True])
def test_load_url_retries_connection_reset(wrapped):
    error = ConnectionResetError(104, 'reset')
    if wrapped:
        error = URLError(error)
    with patch('colcon_mixin.mixin.repository.urlopen',
               side_effect=[error, BytesIO(b'recovered')]) as open_url:
        assert load_url('http://127.0.0.1/', retry=1, retry_period=0,
                        auth=None) == 'recovered'
    assert open_url.call_count == 2


def test_load_url_exhausts_connection_reset_retries():
    error = ConnectionResetError(104, 'reset')
    with patch('colcon_mixin.mixin.repository.urlopen',
               side_effect=error) as open_url:
        with pytest.raises(ConnectionResetError) as exc:
            load_url('http://127.0.0.1/', retry=1, retry_period=0, auth=None)
    assert exc.value.errno == error.errno
    assert open_url.call_count == 2
