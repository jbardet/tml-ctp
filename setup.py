#!/usr/bin/env python

# Copyright 2023-2024 Lausanne University and Lausanne University Hospital, Switzerland & Contributors

# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""`Setup.py` for TML-CTP."""

from setuptools import setup

from tml_ctp.info import __version__


def main():
    """Main function of TML-CTP ``setup.py``"""
    # The version is single-sourced from tml_ctp/info.py.
    setup(
        name="tml_ctp",
        version=__version__,
    )


if __name__ == "__main__":
    main()
