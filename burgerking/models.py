class Product('models'.Model):
  title='models'.Charfield(max_length=100)
  description='models'.TextField()
  img='models'.ImageField(upload_to='products/')
  price='models'.DecimalField(max_digits=20,decimal_places=2)
  category='models'.CharField(max_length=20,choices=(("b","Burger"),("s","Snacks"),("be","Beverages")))
  def str(self):
    return self.title