import cv2
import time
import sys
import os

def main():
    if len(sys.argv) < 3:
        print("Usage: python takeImage.py [Enrollment] [Name]")
        enrollment = "Unknown_ID"
        name = "Unknown_Name"
    else:
        enrollment = sys.argv[1]
        name = sys.argv[2]
        
    print(f"Opening webcam to capture images for {name} ({enrollment})...")
    # Initialize the webcam (device index 0 is usually the default camera)
    cam = cv2.VideoCapture(0)
    
    if not cam.isOpened():
        print("Error: Could not open the webcam. Please ensure it is connected.")
        return

    print("Please look at the camera. Capturing will stop automatically.")
    start_time = time.time()
    
    while True:
        # Read a frame from the webcam
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab a frame from the camera.")
            break
            
        # Draw instructions on the frame
        cv2.putText(frame, "Capturing Images... Looking at camera.", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, "(Press 'q' to stop manually)", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                    
        # Display the frame to the user
        cv2.imshow("Image Capture", frame)
        
        # Stop capturing if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
        # Mock the capturing process constraint: stop after 5 seconds automatically
        if time.time() - start_time > 5:
            print("Successfully captured required images (Mock).")
            break

    # Release the webcam resource and close all active OpenCV windows
    cam.release()
    cv2.destroyAllWindows()
    
    # Save the entered Name and Enrollment Number to StudentDetails.csv
    filename = 'StudentDetails.csv'
    file_exists = os.path.isfile(filename)
    
    with open(filename, 'a', encoding='utf-8') as f:
        if not file_exists:
            f.write("Enrollment,Name\n")
        f.write(f"{enrollment},{name}\n")
        
    print(f"Details saved to {filename} successfully.")
    print("Image capturing process has finished.")

if __name__ == "__main__":
    main()
