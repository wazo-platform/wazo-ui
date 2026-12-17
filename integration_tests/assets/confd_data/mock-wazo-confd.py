#!/usr/bin/env python3
# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

import sys

from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/1.1/users', methods=['GET'])
def list_users():
    return jsonify({'items': [], 'total': 0})


if __name__ == '__main__':
    port = int(sys.argv[1])
    app.run(host='0.0.0.0', port=port)
