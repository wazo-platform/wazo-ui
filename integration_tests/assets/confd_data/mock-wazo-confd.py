#!/usr/bin/env python3
# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

import sys

from flask import Flask, jsonify

app = Flask(__name__)

SCHEDULE = {
    'id': 1,
    'tenant_uuid': '00000000-0000-4000-8000-000000000001',
    'name': 'office-hours',
    'enabled': True,
    'timezone': None,
    'closed_destination': {'type': 'none'},
    'exceptional_periods': [],
    'open_periods': [],
}


@app.route('/1.1/users', methods=['GET'])
def list_users():
    return jsonify({'items': [], 'total': 0})


@app.route('/1.1/schedules', methods=['GET'])
def list_schedules():
    return jsonify({'items': [SCHEDULE], 'total': 1})


@app.route('/1.1/schedules/<int:schedule_id>', methods=['GET'])
def get_schedule(schedule_id):
    if schedule_id != SCHEDULE['id']:
        return jsonify({'message': 'schedule not found'}), 404
    return jsonify(SCHEDULE)


if __name__ == '__main__':
    port = int(sys.argv[1])
    app.run(host='0.0.0.0', port=port)
