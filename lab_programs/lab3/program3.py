from abc import ABC, abstractmethod
class Product:
  def __init__(self, product_id, name, price, stock):
    if price < 0 or stock < 0:
      raise ValueError("Price and stock cannot be negative")
    self.product_id, self.name = product_id, name
    self.price, self.stock = price, stock
  def update_stock(self, quantity):
    if self.stock + quantity < 0:
      raise ValueError("Insufficient stock")
    self.stock += quantity
class ShoppingCart:
  DISCOUNT_RATE = 0.10
  DISCOUNT_THRESHOLD = 5000
  def __init__(self):
    self.__items = {} # product_id -> [Product, quantity]
  def add_item(self, product, quantity):
    if quantity <= 0:
      raise ValueError("Quantity must be positive")
    current = self.__items.get(product.product_id, [product, 0])[1]
    if current + quantity > product.stock:
      raise ValueError("Not enough stock")
    self.__items[product.product_id] = [product, current + quantity]
  def remove_item(self, product_id):
    self.__items.pop(product_id, None)
  def subtotal(self):
    return sum(p.price * qty for p, qty in self.__items.values())
  def discount(self):
    return self.subtotal() * self.DISCOUNT_RATE if (
      self.subtotal() > self.DISCOUNT_THRESHOLD) else 0
  def total(self):
    return self.subtotal() - self.discount()
  def display_cart(self):
    for product, qty in self.__items.values():
      print(f"{product.name}: {qty} x Rs.{product.price}")
    print(f"Subtotal: Rs.{self.subtotal():.2f}")
    print(f"Discount: Rs.{self.discount():.2f}")
    print(f"Payable: Rs.{self.total():.2f}")
  def checkout_items(self):
    return list(self.__items.values())
class Customer:
  customer_count = 0
  def __init__(self, customer_id, name, email):
    if not name.strip():
      raise ValueError("Name is required")
    if not self.valid_email(email):
      raise ValueError("Invalid email")
    self.customer_id, self.name, self.email = customer_id, name, email
    self.cart = ShoppingCart()
    Customer.customer_count += 1
  @staticmethod
  def valid_email(email):
    return isinstance(email, str) and "@" in email and "." in email.split("@")[-1]
  @classmethod
  def total_customers(cls):
    return cls.customer_count
class Payment(ABC):
  @staticmethod
  def valid_amount(amount):
    return amount >= 0
  @abstractmethod
  def process_payment(self, amount):
    pass
class UPIPayment(Payment):
  def __init__(self, upi_id):
    self.upi_id = upi_id
  def process_payment(self, amount):
    if not self.valid_amount(amount):
      return False
    print(f"Simulated UPI payment of Rs.{amount:.2f} via {self.upi_id}")
    return True # classroom simulation, not a real transaction
class CardPayment(Payment):
  def __init__(self, test_label="TEST-CARD"):
    self.test_label = test_label # no real card details
  def process_payment(self, amount):
    if not self.valid_amount(amount):
      return False
    print(f"Simulated card payment of Rs.{amount:.2f}")
    return True
class CashOnDelivery(Payment):
  def process_payment(self, amount):
    if not self.valid_amount(amount):
      return False
    print(f"COD order confirmed. Rs.{amount:.2f} due on delivery.")
    return True
def checkout(cart, payment):
  items = cart.checkout_items()
  if not items:
    raise ValueError("Cart is empty")
  # Revalidate stock immediately before payment
  for product, quantity in items:
    if quantity > product.stock:
      print(f"Checkout failed: {product.name} stock changed.")
      return False
  amount = cart.total()
  if not payment.process_payment(amount):
    print("Payment failed; stock unchanged.")
    return False
  # Reduce stock only after successful payment / COD confirmation
  for product, quantity in items:
    product.update_stock(-quantity)
  print("Order placed successfully.")
  return True
# Demo
laptop = Product(101, "Laptop", 50000, 5)
mouse = Product(102, "Mouse", 500, 10)
keyboard = Product(103, "Keyboard", 1500, 8)
customer = Customer("C01", "vishnu", "vishnu@example.com")
customer.cart.add_item(mouse, 2)
customer.cart.display_cart()
# Same checkout function accepts any Payment implementation
checkout(customer.cart, UPIPayment("learner@demo"))
print("Remaining mouse stock:", mouse.stock)
print("Customers:", Customer.total_customers())
# Other examples:
# checkout(customer.cart, CardPayment())
# checkout(customer.cart, CashOnDelivery())
