"""
Method chaining is the process of calling 
one method from another method.
"""

class grandparent:
    def cook(self):
        print("Grandparent can cool biriyani")

class parent(grandparent):
    def cook(self):
        print("parent cook maggiee")
        super().cook()

class child(parent):
    def cook(self):
        print("child wont cook.")
        super().cook()

c=child()
c.cook()

#or

class grandparent:
    def cook(self):
        print("Grandparent can cook biriyani")

class parent(grandparent):
    def cook(self):
        print("parent cook maggiee")

class child(parent):
    def cook(self):
        print("child wont cook.")
        super().cook()
        super(parent,self).cook()    #hear we can envoke parent of parent method i.e grandparent

c=child()
c.cook()