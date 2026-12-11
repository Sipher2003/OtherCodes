# # class animal:
# #     def __init__(self,name,age):
# #         self.name=name 
# #         self.age=age
    
# #     def bark(self):
# #         print(f"{self.name} is barking") 
    
# #     def aged(self):
# #         print(f"Its age is {self.age}")

# # class dog(animal):
    
# #     def info(self):
# #         print(f"The dog name is {self.name} and its age is {self.age}")


# # dog1=dog("Bruno",age=10)
# # dog1.bark()
# # dog1.aged()
# # dog1.info()
        
# class bird:
#     def __init__(self,name):
#         self.name=name
    
#     def fly(self):
#         print(f"the name is {self.name} and it flyies")
    
# class parrot(bird):
#     def fly(self):
#         print(f"the name is {self.name} and it flies and sings")
        

# par=parrot("tota")
# par.fly()


class animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def names(self):
        print(f"name is {self.name}")

class cat(animal):
    def names(self):
        print(f"name is {self.name}")

ani=cat("Zebra",10)
ani.names()
        