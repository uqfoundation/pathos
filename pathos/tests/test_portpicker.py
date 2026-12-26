#!/usr/bin/env python
#
# Author: Mike McKerns (mmckerns @caltech and @uqfoundation)
# Copyright (c) 1997-2016 California Institute of Technology.
# Copyright (c) 2016-2026 The Uncertainty Quantification Foundation.
# License: 3-clause BSD.  The full license text is available at:
#  - https://github.com/uqfoundation/pathos/blob/master/LICENSE

from pathos.portpicker import portnumber, randomport


def test_portnumber():
    pick = portnumber(min=65530)
    ports = sorted(pick() for i in range(6))
    assert ports == list(range(65530, 65536))


def test_randomport():
    assert randomport(min=65535) == 65535


if __name__ == '__main__':
    test_portnumber()
    test_randomport()
