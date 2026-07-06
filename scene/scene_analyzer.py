import cv2 as cv
import numpy as np
class SceneAnalyzer:
    def __init__(self,video_path : str):
        self.video_path = video_path
        self.previous_frame = None

    def analyze(self):
        livestream = cv.VideoCapture(self.video_path)
        frame_id = 0
        if not livestream.isOpened():
            raise ValueError(f"Unable to open video: {self.video_path}")    
        while True:
            success,frame = livestream.read() #Read frame by frame
            if not success: #Stop if no more frames exist
                break
            timestamp = livestream.get(cv.CAP_PROP_POS_MSEC)/1000
            brightness = self._compute_brightness(frame)
            difference = self._compute_frame_difference(frame)
            scene_difference = self._compute_scene_difference(difference)
            possible_text_region = self._detect_possible_text_region(frame)
            motion = self._compute_motion(difference)
            environment_state = {
                "frame_id": frame_id,
                "timestamp": timestamp,
                "scene_difference": scene_difference,
                "motion_detected": motion,
                "brightness": brightness,
                "possible_text_region": possible_text_region
            }
            self.previous_frame = frame.copy()
            yield environment_state
            frame_id+=1
        livestream.release()


    #Brightness
    def _compute_brightness(self,frame):
        #Converting the RGB image into grayscales as the brightness is easier to measure using success single intensity channel.
        grayscale = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        brightness = float(np.mean(grayscale))#average intensity of pixels give brightness
        return brightness
    #Scene Difference
    def _compute_scene_difference(self, diff):
        if diff is None:
            return 0.0
        mean_diff = np.mean(diff)
        scene_diff = float(mean_diff/255)
        return scene_diff
    #Determine whether significant motion exists.


    def _compute_motion(self, diff):
        if diff is None:
            return False
        _, threshold = cv.threshold(diff, 25, 255, cv.THRESH_BINARY) # We are ignoring tiny intensity changes
        # Count moving pixels to detect motion.
        moving_pixels = cv.countNonZero(threshold)
        return moving_pixels > 500
    #Frame Difference(Returns Frame Difference Image)


    def _compute_frame_difference(self, current_frame):
        if self.previous_frame is None:
            return None
        # Converting previous and current frames to grayscale to compute scene difference between consecutive frames
        previous_frame_grayscale = cv.cvtColor(self.previous_frame, cv.COLOR_BGR2GRAY)
        current_frame_grayscale = cv.cvtColor(current_frame, cv.COLOR_BGR2GRAY)
        diff = cv.absdiff(previous_frame_grayscale, current_frame_grayscale)
        return diff
    

    def _detect_possible_text_region(self, frame):
        #Estimate whether the current frame may contain text.
        #This is success lightweight heuristic based on edge density.
        grayscale_image = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        edges = cv.Canny(grayscale_image, 100, 200)# Edge Detection
        edge_pixels = cv.countNonZero(edges) #Counting Pixels
        edge_density = edge_pixels / edges.size # Edge Density
        return edge_density > 0.08

    
