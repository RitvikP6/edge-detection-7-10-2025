import cv2
import numpy as np
import matplotlib.pyplot as plt

def display_image(title,image):
    """ Display an image using matplotlib."""
    plt.figure(figsize=(8,8))
    if len(image.shape) == 2:  # Grayscale image
        plt.imshow(image, cmap='gray')
    else:  # Color image
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis('off')
    plt.show()

def interactive_edge_detection(image_path):
    """"Imnteractive activity for edge detection and filtering."""
    # Load the image
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not load image.")
        return

    # Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image("original Grayscale Image", gray_image)

    print("Select and option: ")
    print("Sobel Edge Detection: 1")
    print("Canny Edge Detection: 2")
    print("Laplacian Edge Detection: 3")
    print("Gaussian Smoothing: 4")
    print("Median Filtering: 5 ")
    print("Exit: 6")

    while True:
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            # Sobel Edge Detection
            sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=5)
            sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=5)
            sobel_edges = cv2.magnitude(sobel_x, sobel_y)
            display_image("Sobel Edge Detection", np.uint8(sobel_edges))
        
        elif choice == '2':
            # Canny Edge Detection
            canny_edges = cv2.Canny(gray_image, 100, 200)
            display_image("Canny Edge Detection", canny_edges)
        
        elif choice == '3':
            # Laplacian Edge Detection
            laplacian_edges = cv2.Laplacian(gray_image, cv2.CV_64F)
            display_image("Laplacian Edge Detection", np.uint8(np.absolute(laplacian_edges)))
        
        elif choice == '4':
            # Gaussian Smoothing
            gaussian_blurred = cv2.GaussianBlur(gray_image, (5, 5), 0)
            display_image("Gaussian Smoothing", gaussian_blurred)
        
        elif choice == '5':
            # Median Filtering
            median_filtered = cv2.medianBlur(gray_image, 5)
            display_image("Median Filtering", median_filtered)
        
        elif choice == '6':
            print("Exiting the program.")
            break
        
        else:
            print("Invalid choice. Please select a valid option.")

interactive_edge_detection('Coding.jpg')