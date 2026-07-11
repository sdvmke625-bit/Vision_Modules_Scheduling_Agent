import cv2 as cv
import numpy as np
class SceneAnalyzer:
    def __init__(self):
        self.previous_frame = None

    # Extract lightweight environmental features from the current frame to  build the runtime environment state.
    def analyze(self, frame, frame_id, timestamp):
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
    
        return environment_state


    # Compute the average brightness of the current frame.
    def _compute_brightness(self,frame):
        # Convert the frame to grayscale so each pixel has a single intensity value. Brightness is estimated using these intensity values.
        grayscale = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        brightness = float(np.mean(grayscale))  # Average grayscale intensity (0-255).
        return brightness
    # Normalize the average frame difference into a value between 0 and 1.
    def _compute_scene_difference(self, diff):
        if diff is None:
            return 0.0
        mean_diff = np.mean(diff)
        scene_diff = float(mean_diff/255)
        return scene_diff
    

    # Estimate whether significant motion is present between consecutive frames.
    def _compute_motion(self, diff):
        if diff is None:
            return False
        _, threshold = cv.threshold(diff, 25, 255, cv.THRESH_BINARY) # Ignore small pixel intensity changes caused by noise or minor lighting variations.
        # Count pixels classified as moving after thresholding.
        moving_pixels = cv.countNonZero(threshold)
        return moving_pixels > 500
   

    # Compute the absolute pixel-wise difference between the previous and current frame.
    def _compute_frame_difference(self, current_frame):
        if self.previous_frame is None:
            return None
        # Convert both frames to grayscale before comparing their pixel intensities.
        previous_frame_grayscale = cv.cvtColor(self.previous_frame, cv.COLOR_BGR2GRAY)
        current_frame_grayscale = cv.cvtColor(current_frame, cv.COLOR_BGR2GRAY)
        diff = cv.absdiff(previous_frame_grayscale, current_frame_grayscale)
        return diff
    
 # Estimate whether the frame may contain text using edge density.
    def _detect_possible_text_region(self, frame):
        grayscale_image = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        edges = cv.Canny(grayscale_image, 100, 200)# Edge Detection
        edge_pixels = cv.countNonZero(edges) #Counting Pixels
        edge_density = edge_pixels / edges.size # Edge Density
        return edge_density > 0.08

    
