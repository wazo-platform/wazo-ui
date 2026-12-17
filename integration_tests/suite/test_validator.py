# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, equal_to

from .helpers.base import IntegrationTest


class TestValidator(IntegrationTest):
    asset = 'base'

    def setUp(self):
        self.browser.logout()

    def test_submit_enabled_after_ajax_refills_required_select(self):
        page = self.browser.login
        disabled = page.driver.execute_async_script(
            '''
            var done = arguments[arguments.length - 1];
            var form = $(
              '<form>' +
              '<select name="queue" required><option value="1">q</option></select>' +
              '<input type="submit">' +
              '</form>'
            ).appendTo('body');
            var select = form.find('select').val('1');
            form.validator();
            form.validator('validate');

            // Same as the plugin scripts: empty the select, refill it with AJAX.
            select.empty();
            $.ajax({url: window.location.href, success: function () {
              select.append($('<option></option>').attr('value', '1').text('q'));
              select.val('1');
            }});

            $(document).one('ajaxStop', function () {
              setTimeout(function () {
                done(form.find('[type=submit]').hasClass('disabled'));
              }, 100);
            });
            '''
        )

        assert_that(disabled, equal_to(False))
