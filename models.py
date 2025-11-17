from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Customer(db.Model):
    __tablename__ = 'Customer'
    custId = db.Column(db.Integer, primary_key=True)
    companyname = db.Column(db.String(40))
    contactName = db.Column(db.String(30))
    contactTitle = db.Column(db.String(30))

    def __repr__(self):
        return f"<Customer {self.companyname}>"
        
class SalesOrder(db.Model):
    __tablename__ = 'SalesOrder' 
    orderId = db.Column(db.Integer, primary_key=True)
    custId = db.Column(db.Integer, db.ForeignKey('Customer.custId'))  # FK hacia Customer
    orderDate = db.Column(db.Date)
    shipCountry = db.Column(db.String(15))
    shipperId = db.Column(db.Integer, db.ForeignKey('Shipper.shipperId'))

    customer = db.relationship('Customer', backref='orders') # orders = como se ve SalesOrder desde Customer

    def __repr__(self):
        return f"<SalesOrder {self.orderId}>"

class Shipper(db.Model):
    __tablename__ = "Shipper"
    shipperId = db.Column(db.Integer, primary_key=True)
    companyname = db.Column(db.String(40))

    def __repr__(self):
        return f"<Shipper {self.companyname}>"

class OrderDetail(db.Model):
    __tablename__ = "OrderDetail"
    orderDetailId = db.Column(db.Integer, primary_key=True)
    orderId = db.Column(db.Integer, db.ForeignKey("SalesOrder.orderId"))

    salesOrder = db.relationship("SalesOrder", backref="details")