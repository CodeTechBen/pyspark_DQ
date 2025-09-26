'''This tests the data extraction script'''
from data_extract import get_data
from unittest.mock import patch, MagicMock

def test_get_data():
    '''Test the get_data function'''
    mock_response = MagicMock()
    mock_response.json.return_value = [
        {"id": 1, "title": "Product 1", "price": 10.0},
        {"id": 2, "title": "Product 2", "price": 20.0}
    ]
    
    with patch('data_extract.requests.get', return_value=mock_response):
        df = get_data("https://fakestoreapi.com/products")
        assert not df.empty
        assert list(df.columns) == ["id", "title", "price"]
        assert len(df) == 2

