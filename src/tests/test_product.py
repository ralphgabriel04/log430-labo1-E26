from daos.product_dao import ProductDAO
from models.product import Product

dao = ProductDAO()

def test_product_select():
    product_list = dao.select_all()
    assert len(product_list) >= 3

def test_product_insert():
    product = Product(None, 'Casque audio', 'Sony', 129.99)
    dao.insert(product)
    product_list = dao.select_all()
    names = [p.name for p in product_list]
    assert product.name in names

def test_product_update():
    product = Product(None, 'Webcam HD', 'Logitech', 79.99)
    assigned_id = dao.insert(product)

    corrected_price = 59.99
    product.id = assigned_id
    product.price = corrected_price
    dao.update(product)

    product_list = dao.select_all()
    updated = [p for p in product_list if p.id == assigned_id]
    assert len(updated) == 1
    assert float(updated[0].price) == corrected_price

    # cleanup
    dao.delete(assigned_id)

def test_product_delete():
    product = Product(None, 'Clé USB', 'Kingston', 14.99)
    assigned_id = dao.insert(product)
    dao.delete(assigned_id)

    new_dao = ProductDAO()
    product_list = new_dao.select_all()
    ids = [p.id for p in product_list]
    assert assigned_id not in ids
