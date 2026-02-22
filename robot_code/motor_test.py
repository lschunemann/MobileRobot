import time
import YB_Pcb_Car

bot = YB_Pcb_Car.YB_Pcb_Car()

print("Testing Forward...")
bot.Car_Run(50, 50)  # 50% speed
time.sleep(1)

print("Testing Strafe Left (Mecanum Check)...")
bot.Car_Left(50, 50)
time.sleep(1)

print("Stopping...")
bot.Car_Stop()