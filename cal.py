while True:

  option = int(input(f"Welcome to Crypto P&L Calculator\n"
                   f"1. Long\n2. Short\nChoose option:"))

  if option == 1:
  #input for margin leverage and entry price
    margin = int(input("Enter Margin in USDT: "))
    leverage = int(input("Enter Leverage in X: "))
    entry_price = int(input("Enter Entry price in USDT: "))
    target_price = int(input("Enter Target price in USDT: "))
    if target_price<=entry_price:
      print("Target Should be greater than entry price in Long Position")
      continue

    else:

      #formulas for total p&l calculation
      position_size = margin * leverage
      move = margin/position_size
      move_in_usdt = int(entry_price*move)
      actual_loss_price = int(entry_price - move_in_usdt)
      profit = (target_price - entry_price) * position_size / entry_price
  
      print(f"Based on your total margin and leverage {move}% of {entry_price} is {move_in_usdt}\n"
            f"Wallet wipes out if price falls to {actual_loss_price}\n"
            f"If price rises to {target_price}, profit will be {profit} USDT")
      break
  


  elif option == 2:
  #input for margin leverage and entry price
    margin = int(input("Enter Margin in USDT: "))
    leverage = int(input("Enter Leverage in X: "))
    entry_price = int(input("Enter Entry price in USDT: "))
    target_price = int(input("Enter Target price in USDT: "))

    if target_price>=entry_price:
      print("Target Should be less than entry price in Short Position")
      continue

    else:


      #formulas for total p&l calculation
      position_size = margin * leverage
      move = int(margin/position_size *100)
      move_in_usdt = int(entry_price*move)
      actual_loss_price = int(entry_price + move_in_usdt)
      profit = (entry_price - target_price ) * position_size / entry_price
  
      print(f"Based on your total margin and leverage {move}% of {entry_price} is {move_in_usdt}\n"
            f"Wallet wipes out if price falls to {actual_loss_price}\n"
            f"If price rises to {target_price}, profit will be {profit} USDT")
      break

  else:
    print("Invalid choice")
    
