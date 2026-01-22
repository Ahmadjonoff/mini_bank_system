import pytest
from unittest.mock import MagicMock
from services import BankService
from models import Account

def test_transfer_insufficent_funds():
    mock_repo = MagicMock()
    sender = Account(1, 'Ali', 50.0)
    mock_repo.get_by_id.return_value = sender

    service = BankService(mock_repo)
    with pytest.raises(ValueError) as exc:
        service.transfer_money(1, 2, 100.0)

    assert "mablag' yetarli emas" in str(exc.value)
    mock_repo.transter.assert_not_called()