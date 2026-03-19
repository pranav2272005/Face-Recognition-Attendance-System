import os  # accessing the os functions
import sys
import cv2

import check_camera
import capture_Image
import train_Image
import recognize


# creating the title bar function

def title_bar():
    os.system('cls' if os.name == 'nt' else 'clear')

    # colors
    cyan = "\033[96m"
    reset = "\033[0m"
    bold = "\033[1m"

    print(cyan + bold)
    print("==============================================")
    print("      FACE RECOGNITION ATTENDANCE SYSTEM      ")
    print("==============================================" + reset)


# creating the user main menu function

def mainMenu():
    while True:
        title_bar()

        print()
        print(" Actions")
        print("  [1] Check Camera")
        print("  [2] Capture Faces")
        print("  [3] Train Images")
        print("  [4] Recognize & Attendance")
        print("  [5] Quit")
        print()

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            checkCamera()
        elif choice == "2":
            CaptureFaces()
        elif choice == "3":
            Trainimages()
        elif choice == "4":
            RecognizeFaces()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")
            input("Press Enter to continue...")


# ---------------------------------------------------------
# calling the camera test function from check camera.py file

def checkCamera():
    check_camera.camer()
    # ensure all OpenCV windows are closed before returning to menu
    cv2.destroyAllWindows()
    input("Press Enter to return to menu...")


# --------------------------------------------------------------
# calling the take image function form capture image.py file

def CaptureFaces():
    capture_Image.takeImages()
    # ensure all OpenCV windows are closed before returning to menu
    cv2.destroyAllWindows()
    input("Press Enter to return to menu...")


# -----------------------------------------------------------------
# calling the train images from train_images.py file

def Trainimages():
    train_Image.TrainImages()
    # ensure all OpenCV windows are closed before returning to menu
    cv2.destroyAllWindows()
    input("Press Enter to return to menu...")


# --------------------------------------------------------------------
# calling the recognize_attendance from recognize.py file

def RecognizeFaces():
    recognize.recognize_attendence()
    # ensure all OpenCV windows are closed before returning to menu
    cv2.destroyAllWindows()
    input("Press Enter to return to menu...")


# ---------------main driver ------------------
if __name__ == "__main__":
    mainMenu()
