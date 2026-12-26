#!/usr/bin/env python
#
# Author: Mike McKerns (mmckerns @caltech and @uqfoundation)
# Copyright (c) 1997-2016 California Institute of Technology.
# Copyright (c) 2016-2026 The Uncertainty Quantification Foundation.
# License: 3-clause BSD.  The full license text is available at:
#  - https://github.com/uqfoundation/pathos/blob/master/LICENSE

import pathos.profile as pr


def test_get_stats():
    pr.disable_profiling()
    assert pr.get_stats() is None
    pr.enable_profiling()
    assert pr.get_stats() == []
    pr.disable_profiling()
    assert pr.get_stats() is None


if __name__ == '__main__':
    test_get_stats()
