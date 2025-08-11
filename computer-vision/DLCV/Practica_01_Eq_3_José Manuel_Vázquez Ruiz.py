import cv2
import numpy as np
import RPi.GPIO as GPIO

#Setup modo GPIO
GPIO.setmode(GPIO.BCM)

#Variables globales
LED_PIN_G=22
LED_PIN_R=17
LED_PIN_Y=27
SUMA = 7500

#Setup pines GPIO
GPIO.setup(LED_PIN_G, GPIO.OUT)
GPIO.setup(LED_PIN_R, GPIO.OUT)
GPIO.setup(LED_PIN_Y, GPIO.OUT)

cap=cv2.VideoCapture(0)

lower_r=np.array([0,130,137])
upper_r=np.array([10,255,255])

lower_g=np.array([37,36,106])
upper_g=np.array([62,255,255])

lower_y=np.array([16,82,109])
upper_y=np.array([29,235,255])

def red(img):
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv,lower_r,upper_r)
    _, mask1=cv2.threshold(mask,254,255,cv2.THRESH_BINARY)
    if np.sum(mask1) > SUMA:
       cv2.putText(frame,("RED"),(10,60),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,255),2)
       GPIO.output(LED_PIN_R, GPIO.HIGH)
    else:
        GPIO.output(LED_PIN_R, GPIO.LOW)

def green(img):
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv,lower_g,upper_g)
    _,mask1=cv2.threshold(mask,254,255,cv2.THRESH_BINARY)
    if np.sum(mask1) > SUMA:
       cv2.putText(frame,("Green"),(10,100),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)
       GPIO.output(LED_PIN_G, GPIO.HIGH)
    else:
        GPIO.output(LED_PIN_G, GPIO.LOW)

def yellow(img):
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv,lower_y,upper_y)
    _,mask1=cv2.threshold(mask,254,255,cv2.THRESH_BINARY)
    if np.sum(mask1) > SUMA:
       cv2.putText(frame,("Yellow"),(10,140),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,255),2)
       GPIO.output(LED_PIN_Y, GPIO.HIGH)
    else:
        GPIO.output(LED_PIN_Y, GPIO.LOW)

while True:
    ret,frame=cap.read()
    frame=cv2.resize(frame,(640,480))
    red(frame)
    green(frame)
    yellow(frame)     
    cv2.imshow("FRAME",frame)
    if cv2.waitKey(1)&0xFF==27:
        break
        GPIO.cleanup()
cap.release()
cv2.destroyAllWindows()