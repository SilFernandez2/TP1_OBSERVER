from beverages import Espresso, DarkRoast, HouseBlend, Decaf, Beverage
from condiments import Mocha, Whip, Soy, Caramel

def main():
    print("Bienvenido a Mensita UNSAM Coffee!")
    print("--- Preparando pedidos ---")

    # Pedido 1: Espresso simple
    b1 = Espresso()
    print(f"Pedido 1: {b1.get_description()} (${b1.cost():.2f})")

    #Pedido 2: DarkRoast simple
    b2 = Whip(Mocha(Mocha(DarkRoast)))
    print(f"Pedido 2: {b2.get_description()} (${b2.cost():.2f}")

    #Pedido 3: HouseBlend + Soy + Mocha + Whip
    b3 = Whip(Mocha(Soy(HouseBlend)))
    print(f"Pedido 3: {b3.get_description()} (${b3.cost():.2f}")

    #Pedido 4: Espresso + Caramel
    b4 = Caramel(Espresso())
    print(f"Pedido 4: {b4.get_description()} (${b4.cost():.2f}")

    #Pedido 5: HouseBlend + doble Caramel
    b5 = Caramel(Caramel(HouseBlend()))
    print(f"Pedido 4: {b4.get_description()} (${b4.cost():.2f}")

    #Pedido 6: Decaf + Soy + Whip + Caramel (cambiando size en la cadena decorada)

    b6 = Caramel(Whip(Soy(Decaf())))
    b6.set_size(Size.GRANDE) #PROPAGA HACIA ADENTRO 

    print(f"Pedido 6: {b6.get_description()} ({b6.get_size().label}) ${b4.cost():.2f}")

    #Pedidos con tamaños
    #Pedido A: HouseBlend Venti + Soy 
    bA = Soy(HouseBlend())
    bA.set_size(size.VENTI)
    print(f" Pedido VENTI: {bA.se_description()} ({bA.get_size().label}) ${bA.coast():.2f}")

    #Pedido B: Espresso GRANDE  + Caramel 
    bB = Caramel(Espresso())
    bB.set_size(size.GRANDE)
    print(f" Pedido GRANDE: {bB.se_description()} ({bB.get_size().label}) ${bB.coast():.2f}")

     #Pedido C: DarkRoast Tall  + Soy + Whip 
    bC = Whip(Soy(DarkRoast()))
    bC.set_size(size.TALL)
    print(f" Pedido Tall: {bC.se_description()} ({bC.get_size().label}) ${bC.coast():.2f}")


if __name__ == "__main__":
    main()
