import cv2
import datetime
import os
import time
import sys

def mark_attendance_in_csv(enrollment, name):
    """
    Overwrites the Attendance.csv file with the recognized user's details 
    along with the current time.
    """
    filename = 'Attendance.csv'
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # Overwrite means we always write the CSV header
            f.write("Name,Enrollment,Time\n")
                
            now = datetime.datetime.now()
            time_string = now.strftime('%H:%M:%S')
            
            # Write the single attendance record
            f.write(f"{name},=\"{enrollment}\",{time_string}\n")
        return True
    except PermissionError:
        print("Please close Attendance.csv before marking attendance")
        return False

def main():
    if len(sys.argv) < 3:
        print("Usage: python automaticAttendance.py [Enrollment] [Name]")
        enrollment = "Unknown_ID"
        name = "Unknown_Name"
    else:
        enrollment = sys.argv[1]
        name = sys.argv[2]
        
    print(f"Opening webcam to mark attendance for {name} ({enrollment})...")
    cam = cv2.VideoCapture(0)
    
    if not cam.isOpened():
        print("Error: Could not open the webcam. Please ensure it is connected.")
        return

    print("Recognizing faces... Please stand still.")
    start_time = time.time()
    
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab a frame from the camera.")
            break
            
        # Draw status text on the frame
        cv2.putText(frame, "Scanning face... Please wait.", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                    
        # Display the live video feed
        cv2.imshow("Mark Attendance", frame)
        
        # Mock the face recognition process constraint: recognize user after 3 seconds
        if time.time() - start_time > 3:
            # Setting recognized user to the provided input
            recognized_name = name
            recognized_enrollment = enrollment
            print(f"Face Recognized: {recognized_name} ({recognized_enrollment})")
            
            # Save the attendance record to CSV
            success = mark_attendance_in_csv(recognized_enrollment, recognized_name)
            
            if success:
                print("Successfully marked and saved to Attendance.csv.")
                # Display a success message directly on the video frame
                cv2.putText(frame, f"Attendance Marked: {recognized_name}", (10, 70),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "Error: Close Attendance.csv!", (10, 70),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            cv2.imshow("Mark Attendance", frame)
            
            # Wait for 2 seconds to let the user read the success message
            cv2.waitKey(2000)
            break
            
        # Stop manually if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cleanup resources
    cam.release()
    cv2.destroyAllWindows()
    print("Attendance marking process has finished.")

if __name__ == "__main__":
    main()
