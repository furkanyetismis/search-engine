# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from types import SimpleNamespace
from unittest import mock

from odoo.exceptions import UserError
from odoo.tests import TransactionCase

from odoo.addons.connector_typesense.tools.adapter import TypesenseAdapter


class TestTypesenseIndexErrors(TransactionCase):
    def test_index_error_count(self):
        client = mock.MagicMock()
        documents = client.collections.__getitem__.return_value.documents
        documents.import_.return_value = [
            {"success": True},
            {"success": False, "error": "Bad document"},
        ]
        adapter = TypesenseAdapter(None, SimpleNamespace(name="my_index"))
        with (
            mock.patch.object(TypesenseAdapter, "_get_ts_client", return_value=client),
            self.assertRaisesRegex(UserError, "nbr errors: 1, total: 2"),
        ):
            adapter.index([{"id": 1}, {"id": 2}])
