import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '../.env'))

YANDEX_IAM_TOKEN = os.environ.get('YANDEX_IAM_TOKEN')
YANDEX_CATALOG_ID = os.environ.get('YANDEX_CATALOG_ID')