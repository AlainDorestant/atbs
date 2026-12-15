def display_inventory(inventory):
    print('Inventory: ')
    total = 0
    for k,v in inventory.items():
        print(f'{str(v)} {str(k)}' )
        total += v
    print(f'Total number of items: {total}')
def add_to_inventory(inv, added_items):
    for i in added_items:
        if i in inv:
           inv[i] += 1
        else:
            inv[i] = 1
    return inv



def main():
    inv = {'gold coin': 42, 'rope': 1}
    stuff = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}
    dragon_loot = ['gold coin', 'dagger', 'gold coin', 'gold coin', 'ruby']
    inv = add_to_inventory(inv, dragon_loot)
    display_inventory(inv)
    display_inventory(stuff)

main()
