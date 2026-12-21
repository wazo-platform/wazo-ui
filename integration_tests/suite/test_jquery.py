# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, equal_to

from .helpers.base import IntegrationTest


class TestJQuery(IntegrationTest):
    asset = 'base'

    def setUp(self):
        self.browser.logout()

    def test_jquery_version(self):
        page = self.browser.login
        version = page.driver.execute_script('return jQuery.fn.jquery;')

        assert_that(version, equal_to('3.8.0'))

    def test_html_accepts_self_removing_script(self):
        page = self.browser.login
        error = page.driver.execute_script(
            '''
            var target = $('<div></div>').appendTo('body');
            try {
              target.html(
                '<script>document.currentScript.remove();<' + '/script>'
              );
              return null;
            } catch (e) {
              return String(e);
            }
            '''
        )

        assert_that(error, equal_to(None))
