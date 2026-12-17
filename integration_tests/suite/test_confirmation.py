# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, equal_to

from .helpers.base import IntegrationTest


class TestConfirmation(IntegrationTest):
    asset = 'base'

    def setUp(self):
        self.browser.logout()

    def test_apply_button_follows_link(self):
        page = self.browser.login
        href = page.driver.execute_script(
            '''
            var link = $('<a href="/confirmed" title="Sure?">Delete</a>').appendTo('body');
            link.confirmation('show');
            return $('.popover.confirmation [data-apply=confirmation]').attr('href');
            '''
        )

        assert_that(href, equal_to('/confirmed'))
