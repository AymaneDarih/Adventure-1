
#create stores
import random
freelancers = {'name':'freelancing Shop','brian': 70, 'black knight':20, 'biccus diccus':100, 'grim reaper':500, 'minstrel':-15}
antiques = {'name':'Antique Shop','french castle':400, 'wooden grail':3, 'scythe':150, 'catapult':75, 'german joke':5}
pet_shop = {'name':'Pet Shop','blue parrot':10, 'white rabbit':5, 'newt': 2}

cart = {}


def quickShopper(shop1, shop2, shop3):
    purse = 1000
    shopChain = [shop1,shop2,shop3]
    for element in shopChain:
        consent = input("Would you like to buy ? :")
        if consent == "nwt":
            rndm = random.randint(1, len(list((element.items()))) - 1)
            el1 = list((element.items()))[rndm][0]
            el2 = list((element.items()))[rndm][1]
            purse-=el2    
            cart.update({el1:el2})
            del element[el1]
        elif consent == 'exit':
            print("Shop skipped")
    print(cart)
    print(f"Coins left: {purse}")
    

quickShopper(freelancers, antiques, pet_shop)



