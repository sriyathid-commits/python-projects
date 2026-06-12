import cv2
import numpy as np
import sys

def replace_green_screen(foreground_path, background_path, output_path):
    # Load images
    foreground = cv2.imread(foreground_path)
    background = cv2.imread(background_path)

    if foreground is None:
        print(f"❌ Error: Could not load foreground image '{foreground_path}'")
        return
    if background is None:
        print(f"❌ Error: Could not load background image '{background_path}'")
        return

    # Resize background to match foreground
    background = cv2.resize(background, (foreground.shape[1], foreground.shape[0]))

    # Convert to HSV for better color masking
    hsv = cv2.cvtColor(foreground, cv2.COLOR_BGR2HSV)

    # Define green color range
    lower_green = np.array([35, 40, 40])
    upper_green = np.array([85, 255, 255])

    # Create mask for green areas
    mask = cv2.inRange(hsv, lower_green, upper_green)

    # Invert mask to keep non-green parts
    mask_inv = cv2.bitwise_not(mask)

    # Extract foreground without green
    fg_no_green = cv2.bitwise_and(foreground, foreground, mask=mask_inv)

    # Extract background only where green was
    bg_only = cv2.bitwise_and(background, background, mask=mask)

    # Combine both
    final = cv2.add(fg_no_green, bg_only)

    # Save result
    cv2.imwrite(output_path, final)
    print(f"✅ Output saved to {output_path}")

    # Show result
    cv2.imshow("Result", final)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python replace_greenscreen.py <foreground> <background> <output>")
        print("Example: python replace_greenscreen.py greenscreen_sample.jpg new_background.jpg output.jpg")
    else:
        replace_green_screen(sys.argv[1], sys.argv[2], sys.argv[3])
