# Copyright 2019 IBM Corporation All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0

import base64
from cryptography.fernet import Fernet
from . import cryptoutil

class Enginev4():
    ''' Enginev4 uses Fernet encryption.
        See https://cryptography.io/en/latest/fernet.
    '''
    def __init__(self, config, app_uuid):
        self.version = 4
        self.config = config
        self.app_uuid = app_uuid

    def decrypt(self):
        fernet = Fernet(self._derive_key())
        decrypted_bytes = fernet.decrypt(self.config['secret'].encode('utf-8'))
        return decrypted_bytes.decode('utf-8')

    def _derive_key(self):
        key = cryptoutil.derive_key(self.app_uuid.encode('utf-8'),
                                    self.config['salt'].encode('utf-8'),
                                    self.config['iterations'])
        return base64.urlsafe_b64encode(key)
