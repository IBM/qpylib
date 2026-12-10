# Copyright 2019 IBM Corporation All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0

import base64
import string
import secrets
from cryptography.fernet import Fernet
from . import cryptoutil

class Enginev5():
    ''' Enginev5 uses Fernet encryption.
        See https://cryptography.io/en/latest/fernet.

        Unlike Enginev4, the key material is the app's manifest uuid,
        which is stable across app instances, rather than QRADAR_APP_UUID,
        which changes whenever a new app instance is created.
    '''
    # pylint: disable=duplicate-code
    def __init__(self, config, app_uuid):
        ''' app_uuid is the uuid value from the app manifest. '''
        self.version = 5
        self.config = config
        self.app_uuid = app_uuid

    def encrypt(self, clear_text_string):
        fernet = Fernet(self._derive_key())
        encrypted_bytes = fernet.encrypt(clear_text_string.encode('utf-8'))
        return encrypted_bytes.decode('utf-8')

    def decrypt(self):
        fernet = Fernet(self._derive_key())
        decrypted_bytes = fernet.decrypt(self.config['secret'].encode('utf-8'))
        return decrypted_bytes.decode('utf-8')

    def _derive_key(self):
        key = cryptoutil.derive_key(self.app_uuid.encode('utf-8'),
                                    self.config['salt'].encode('utf-8'),
                                    self.config['iterations'])
        return base64.urlsafe_b64encode(key)

    @staticmethod
    def generate_config():
        characters = string.ascii_letters + string.digits + string.punctuation
        salt = ''.join(secrets.choice(characters) for _ in range(16))
        return {'version': 5, 'salt': salt, 'iterations': 100000}
