from flask import Flask, request
from datetime import date
from config import Config
from models import db, Customer, SalesOrder, Shipper
from sqlalchemy import select, distinct
import random

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# ==============================
# RUTAS BÁSICAS
# ==============================
@app.route('/')
def index():
    firstCustId = Customer.query.first().custId
    return f"""
    <h2>Demostración de SQLAlchemy ORM</h2>
    <ul>
        <li><a href="/customers">Listar clientes</a></li>
        <li><a href="/orders">Listar pedidos</a></li>
        <li><a href="/shippers">Listar proveedores</a></li>
        <li><a href="/add-customer">Agregar cliente</a></li>
        <li><a href="/add-order">Agregar pedido</a></li>
        <li><a href="/edit-customer/{firstCustId}">Editar cliente (ID {firstCustId})</a></li>
        <li><a href="/delete-customer/{firstCustId}">Eliminar cliente (ID {firstCustId})</a></li>
        <li><a href="/summary">Resumen clientes/pedidos</a></li>
        <li><a href="/invasion-mundial-uruguaya">Yoruguanización</a></li>
        <li><a href="/reconquista-patriotica">Argentinización</a></li>
    </ul>
    """

# ==============================
# URUGUAYOS, A LA CARGA!!!
# ==============================
@app.route("/invasion-mundial-uruguaya")
def turn_uruguayan():
    pedidos = SalesOrder.query.all()
    if pedidos:
        for p in pedidos:
            p.shipCountry = "Uruguay"
    db.session.commit()
    return "El mundo responde a un único gobierno, la Suiza del Sur"

@app.route("/reconquista-patriotica")
def turn_legitimate():
    pedidos = SalesOrder.query.all()
    if pedidos:
        for p in pedidos:
            if random.randint(0, 1):
                p.shipCountry = "Argentina"
    db.session.commit()
    return "General, las tropas han derrotado la última ciudad fortaleza capital del imperio Uruguayo, Colonia del Sacramento. Existen células aútonomas en el mundo, todavía"

# ==============================
# LISTAR REGISTROS
# ==============================
@app.route('/customers')
def list_customers():
    clientes = Customer.query.all()
    html = "<h3>Clientes</h3>"
    for c in clientes:
        html += f"{c.custId} - {c.companyname} ({c.contactName})<br>"
    return html

@app.route('/orders')
def list_orders():
    pedidos = SalesOrder.query.all()
    html = f"""<h3>Pedidos</h3>
        <p>Filtrar por País:<br/>"""
    paises = db.session.execute(select(distinct(SalesOrder.shipCountry))).scalars().all()
    for pais in paises:
        html += f"<a href='/orders/{pais}'>{pais}</a><br/>"
    html += "</p><br/><br/><br/>"
    for o in pedidos:
        html += f"Pedido {o.orderId} - Cliente: {o.customer.companyname} - País: {o.shipCountry}<br>"
    return html

# PEDIDOS AGRUPADOS POR PAIS

@app.route("/orders/<country>")
def group_orders_by_country(country):
    pedidosFiltrados = SalesOrder.query.filter(SalesOrder.shipCountry == country).all()
    html = f"<h3>Pedidos en {country}</h3>"
    for p in pedidosFiltrados:
        html += f"Pedido {p.orderId} - Cliente: {p.customer.companyname} - País: {p.shipCountry}<br>"
    print(pedidosFiltrados)
    return html

@app.route('/shippers')
def list_shippers():
    proveedores = Shipper.query.all()
    html = "<h3>Proveedores</h3>"
    for p in proveedores:
        html += f"{p.shipperId} - {p.companyname}<br>"
    return html

# ==============================
# INSERTAR REGISTROS
# ==============================
@app.route('/add-customer')
def add_customer():
    nuevo = Customer(companyname="TechWorld", contactName="Laura Díaz", contactTitle="Manager")
    db.session.add(nuevo)
    db.session.commit()
    return f"- Cliente agregado con ID {nuevo.custId}"
@app.route('/add-order')
def add_order():
    cliente = Customer.query.get(94)
    if not cliente:
        return "No hay clientes cargados aún!!"
    pedido = SalesOrder(orderDate=date.today(), shipCountry="Argentina", customer=cliente, shipperId=2)
    db.session.add(pedido)
    db.session.commit()
    return f"- Pedido agregado para {cliente.companyname}"

# ==============================
# MODIFICAR REGISTROS
# ==============================

@app.route('/edit-customer/<int:id>')
def edit_customer(id):
    cliente = Customer.query.get(id)
    if not cliente:
        return "Cliente no encontrado"
    cliente.companyname = cliente.companyname + " (Editado)"
    db.session.commit()
    return f"- Cliente actualizado: {cliente.companyname}"

# ==============================
# ELIMINAR REGISTROS
# ==============================
@app.route('/delete-customer/<int:id>')
def delete_customer(id):
    cliente = Customer.query.get(id)
    if not cliente:
        return "Cliente no encontrado"
    for order in cliente.orders:
        for detail in order.details:
            db.session.delete(detail)
        db.session.delete(order)
    db.session.delete(cliente)
    db.session.commit()
    return f"Cliente eliminado: {cliente.companyname}"

# ==============================
# RESUMEN CLIENTES/PEDIDOS
# ==============================
@app.route('/summary')
def summary():
    clientes = Customer.query.all()
    html = "<h3>Resumen de clientes</h3>"
    for c in clientes:
        html += f"Cliente: {c.companyname} — {len(c.orders)} pedidos<br>"
    return html

# ==============================
# ARRANQUE
# ==============================
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)