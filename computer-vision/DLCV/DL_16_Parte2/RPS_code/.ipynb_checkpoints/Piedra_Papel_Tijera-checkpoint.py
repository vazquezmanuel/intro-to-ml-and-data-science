import random
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time

# import required module
from pygame import mixer  # Load the popular external library
  


cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(3, 640)
cap.set(4, 480)

detector = HandDetector(maxHands=1)

timer = 0
stateResult = False
startGame = False
scores = [0, 0]  # [AI, Player]

while True:
    imgBG = cv2.imread("Resources/BG_v3.png") #795*1193
    success, img = cap.read()
    #img = cv2.flip(img,1)

    imgScaled = cv2.resize(img, (0, 0), None, 0.875, 0.875)
    imgScaled = imgScaled[34:, 80:440]

    # Find Hands
    hands, img = detector.findHands(imgScaled, draw=True,  flipType=True)  # with draw
    #imgScaled = cv2.flip(imgScaled,1)
 
    if startGame:

        if stateResult is False:
            timer = time.time() - initialTime

            timer_text=timer
            if timer >= 4:
                timer_text = 3
    
            
            cv2.putText(imgBG, str(int(timer_text)), (610, 460), cv2.FONT_HERSHEY_PLAIN, 6, (255, 255, 0), 6)

            if timer > 5:
                stateResult = True
                timer = 0

                randomNumber = random.randint(1, 3)
                imgAI = cv2.imread(f'Resources/{randomNumber}.png', cv2.IMREAD_UNCHANGED)
                imgBG = cvzone.overlayPNG(imgBG, imgAI, (164, 300))
  
                if hands:
                    playerMove = None
                    hand = hands[0]
                    fingers = detector.fingersUp(hand)
                    if fingers == [0, 0, 0, 0, 0]:
                        playerMove = 1
                    if fingers == [1, 1, 1, 1, 1]:
                        playerMove = 2
                    if fingers == [0, 1, 1, 0, 0]:
                        playerMove = 3

                    # Player Wins
                    if (playerMove == 1 and randomNumber == 3) or \
                            (playerMove == 2 and randomNumber == 1) or \
                            (playerMove == 3 and randomNumber == 2):
                        scores[1] += 1
                        mixer.init()
                        mixer.music.load('ganador.mp3') #winner
                        mixer.music.play()

                    # AI Wins
                    elif (playerMove == 3 and randomNumber == 1) or \
                            (playerMove == 1 and randomNumber == 2) or \
                            (playerMove == 2 and randomNumber == 3):
                        scores[0] += 1
                        mixer.init()
                        mixer.music.load('lost.mp3')
                        mixer.music.play()
                    else :
                        mixer.init()
                        mixer.music.load('empate.mp3')
                        mixer.music.play()

    imgBG[280:666, 790:1150] = imgScaled
#790-1149 en x 360
#280-666 en y 386
    if stateResult:
        imgBG = cvzone.overlayPNG(imgBG, imgAI, (164, 295))

    cv2.putText(imgBG, str(scores[0]), (430, 251), cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 6)
    cv2.putText(imgBG, str(scores[1]), (815, 251), cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 6)

    
    #cv2.imshow("BG", imgBG)
    
    scale_percent = 120 # percent of original size
    width = int(imgBG.shape[1] * scale_percent / 100)
    height = int(imgBG.shape[0] * scale_percent / 100)
    dim = (width, height)
 
    # resize image
    imgBG = cv2.resize(imgBG, dim, interpolation = cv2.INTER_AREA)
    
    cv2.imshow("BG", imgBG)


    key = cv2.waitKey(1)
    if key == ord('s'):
        startGame = True
        initialTime = time.time()
        stateResult = False

    if key == ord('i'):
        startGame = True
        initialTime = time.time()
        stateResult = False
        scores = [0, 0]  # [AI, Player]



'''
import cv2



cap = cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

#Factor height_img/hieght_zoneforcamera
height_fact = 0


while True:
    imgBG = cv2.imread("Resources/BG.png")
    succes, img = cap.read()
    imgScaled = cv2.resize(img, (0,0), None, height_fact , height_fact)



    cv2.waitKey(1)
'''
