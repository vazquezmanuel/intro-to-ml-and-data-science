import random
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time
import numpy as np
# import required module
from pygame import mixer  # Load the popular external library
  

from keras.models import load_model
import h5py
from tensorflow.keras.utils import  array_to_img, img_to_array, load_img

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(3, 640)
cap.set(4, 480)

detector = HandDetector(maxHands=1)

timer = 0
stateResult = False
startGame = False
scores = [0, 0]  # [AI, Player]

model = load_model('modelo_CNN_Aug.h5')
labels_dict_inv= {0:'papel', 1:'tijera', 2:'piedra'}
#labels_dict_inv= {0:'papel', 1:'tijera', 2:'piedra'}



while True:
    imgBG = cv2.imread("Resources/BG_v3.png") #795*1193
    success, img = cap.read()
    img_aux=np.copy(img)

    #img = cv2.flip(img,1)

    imgScaled = cv2.resize(img, (0, 0), None, 0.875, 0.875)
    imgScaled = imgScaled[34:, 80:440]
    imgScaled_aux=np.copy(imgScaled)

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

                
                randomLabel = np.random.choice(['piedra', 'papel', 'tijera'])
                #randomNumber = 
                imgAI = cv2.imread(f'Resources/{randomLabel}.png', cv2.IMREAD_UNCHANGED)
                imgBG = cvzone.overlayPNG(imgBG, imgAI, (164, 300))
  
                if hands:

                    

                    cv2.imshow("img_aux", imgScaled_aux)          
                    test_image = imgScaled_aux
                    test_image = cv2.resize(test_image, (64, 64))
                    test_image = test_image / 255
                    test_image = img_to_array(test_image)  # this is a Numpy array with shape (180, 180, 3)
                    test_image = test_image.reshape((1,) + test_image.shape)  # this is a Numpy array with shape ((1, 180, 180, 3))
                    prediccion=model.predict(test_image)
                    print(labels_dict_inv[ np.argmax(prediccion) ])

                    
                    
                    playerMove = labels_dict_inv[ np.argmax(prediccion) ]
                    #hand = hands[0]
                    #fingers = detector.fingersUp(hand)
                    #if fingers == [0, 0, 0, 0, 0]:
                    #    playerMove = 1 #piedra
                    #if fingers == [1, 1, 1, 1, 1]:
                    #    playerMove = 2 #papel
                    #if fingers == [0, 1, 1, 0, 0]:
                    #    playerMove = 3 #tijera

                    # Player Wins
                    if (playerMove == 'papel' and randomLabel == 'piedra') or \
                            (playerMove == 'tijera' and randomLabel == 'papel') or \
                            (playerMove == 'piedra' and randomLabel == 'tijera'):
                        scores[1] += 1
                        mixer.init()
                        mixer.music.load('ganador.mp3') #winner
                        mixer.music.play()

                    # AI Wins
                    elif (playerMove == 'papel' and randomLabel == 'tijera') or \
                            (playerMove == 'tijera' and randomLabel == 'piedra') or \
                            (playerMove == 'piedra' and randomLabel == 'papel'):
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
