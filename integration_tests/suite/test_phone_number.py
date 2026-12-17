# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, equal_to

from .helpers.base import IntegrationTest

PHONE_NUMBER_JS = '/wazo_ui.plugins.phone_number.plugin/js/phone_number.js'


class TestPhoneNumber(IntegrationTest):
    asset = 'base'

    def setUp(self):
        self.browser.logout()

    def test_select_main_number_posts_to_current_page(self):
        page = self.browser.login
        url = page.driver.execute_async_script(
            '''
            var done = arguments[arguments.length - 1];
            $.getScript(arguments[0]).done(function () {
                $.ajax = function (options) { done(options.url); };
                try {
                    selectMainPhoneNumber('main-number-uuid');
                } catch (e) {
                    done(e.toString());
                }
            });
            ''',
            PHONE_NUMBER_JS,
        )

        assert_that(url, equal_to(f'{page.driver.current_url}/select_main_number'))
