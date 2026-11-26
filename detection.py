import cv2
from ultralytics import YOLO
import argparse

# Function to load the source (image, video, or webcam)
def loadSource(source_file):
    img_formats = ['jpg', 'jpeg', 'png', 'tif', 'tiff', 'dng', 'webp', 'mpo']  # List of image formats
    key = 1 # 1 = Video, 0 = Image
    frame = None
    cap = None

    # If source is a webcam
    if(source_file == "0"):
        image_type = False  # Not an image, it's video from the webcam
        source_file = 0    
    else:
        image_type = source_file.split('.')[-1].lower() in img_formats  # Check if source is an image

    # Open image or video source
    if(image_type):
        frame = cv2.imread(source_file)  # Read image
        key = 0  # Set key for image
    else:
        cap = cv2.VideoCapture(source_file)  # Open video capture for video or webcam

    return image_type, key, frame, cap

if __name__ == '__main__':
    # Add argument parser for command line input
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=str, default="data/videos/road.mp4", help="Video")  # Source    
    parser.add_argument("--model", type=str, default="yolo26n.onnx", help="Pretrained Model")  # ONNX model file    
    parser.add_argument("--thickness", type=int, default=2, help="Line Thickness on Bounding Boxes")  # Thickness of bounding box lines
    args = parser.parse_args()    

    # Load the YOLO model
    model = YOLO(args.model)    

    source_file = args.source    
    # Load the source (image, video, or webcam)
    image_type, key, frame, cap = loadSource(source_file)
    grabbed = True

    while(1):
        # For video input, read the next frame
        if not image_type:
            (grabbed, frame) = cap.read()

        # Exit if no more frames are grabbed
        if not grabbed:
            exit()

        # Make a copy of the frame
        image = frame.copy()

        # Detection
        results = model(image)
        
        # Plot the detection results on the image
        image = results[0].plot(line_width=args.thickness)        

        # Indicate the image has been processed
        grabbed = False
        # Display the processed image with detections
        cv2.imshow("Detected",image)

        # Exit the loop when 'q' is pressed
        if cv2.waitKey(key) ==  ord('q'):
            break