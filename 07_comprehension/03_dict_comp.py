tea_price_inr = {
    "maasala chai" : 40,
    "Elachi chai" : 50,
    "Green tea" : 30,
    "Lemon tea" : 40
}

tea_price_usd = {tea:price /80 for tea, price in tea_price_inr.items()}
print(tea_price_usd)
