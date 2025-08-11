#from playsound import playsound

#playsound('lost.mp3')

#from pydub import AudioSegment
#from pydub.playback import play
  
# for playing mp3 file
#song = AudioSegment.from_mp3("lost.mp3")
#play(song)

#import vlc
#p = vlc.MediaPlayer("lost.mp3")
#p.play()

from pygame import mixer  # Load the popular external library

mixer.init()
mixer.music.load('winner.mp3')
mixer.music.play()
