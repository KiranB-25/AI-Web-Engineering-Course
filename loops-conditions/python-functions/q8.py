# **kwargs

def pt_key_value(**kwargs):
    print(kwargs)



def pt_key_value(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

pt_key_value(name= "Ali", age= 25, city= "Bahawalpur")
