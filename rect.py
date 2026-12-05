{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "e1ca361c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Enter length of rectangle1:10\n",
      "Enter breadth of rectangle1:5\n",
      "Enter length of rectangle2:8\n",
      "Enter breadth of rectangle2:4\n",
      "Area of rectangle 1 is 50\n",
      "perimeter of rectangle 1 is 30\n",
      "Area of rectangle 2 is 32\n",
      "perimeter of rectangle 2 is 24\n",
      "Rectangle 1 is greater\n"
     ]
    }
   ],
   "source": [
    "\n",
    "class rectangle():\n",
    "    \n",
    "    def get(self,l,b):\n",
    "    \n",
    "        self.l=l\n",
    "        self.b=b\n",
    "\n",
    "    def area(self,l,b):\n",
    "     return l*b\n",
    "\n",
    "    def perimeter(self,l,b):\n",
    "     return 2*(l+b)\n",
    "\n",
    "r1=rectangle()\n",
    "r2=rectangle()\n",
    "l1=int(input(\"Enter length of rectangle1:\"))\n",
    "b1=int(input(\"Enter breadth of rectangle1:\"))\n",
    "l2=int(input(\"Enter length of rectangle2:\"))\n",
    "b2=int(input(\"Enter breadth of rectangle2:\"))\n",
    "\n",
    "p=r1.area(l1,b1)\n",
    "q=r2.area(l2,b2)\n",
    "p1=r1.perimeter(l1,b1)\n",
    "q1=r2.perimeter(l2,b2)\n",
    "\n",
    "print(\"Area of rectangle 1 is\",p)\n",
    "print(\"perimeter of rectangle 1 is\",p1)\n",
    "print(\"Area of rectangle 2 is\",q)\n",
    "print(\"perimeter of rectangle 2 is\",q1)\n",
    "\n",
    "if(p>q):\n",
    "    print(\"Rectangle 1 is greater\")\n",
    "\n",
    "elif(p<q):\n",
    "    print(\"Rectangle 2 is greater\")\n",
    "\n",
    "else:\n",
    "    print(\"Rectangles are equal\")\n",
    "\n",
    " "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "19b13819",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Enter length of Rectangle 1: 10\n",
      "Enter width of Rectangle 1: 5\n",
      "Enter length of Rectangle 2: 8\n",
      "Enter width of Rectangle 2: 4\n",
      "Area of Rectangle 1: 50\n",
      "Area of Rectangle 2: 32\n",
      "Rectangle 1 does not have smaller area\n"
     ]
    }
   ],
   "source": [
    "class Rectangle:\n",
    "    def __init__(self, length, width):\n",
    "        self.__length = length\n",
    "        self.__width = width\n",
    "    def area(self):\n",
    "     return self.__length * self.__width\n",
    "    def __lt__(self, other):\n",
    "     return self.area() < other.area()\n",
    "\n",
    "l1 = int(input(\"Enter length of Rectangle 1: \"))\n",
    "w1 = int(input(\"Enter width of Rectangle 1: \"))\n",
    "l2 = int(input(\"Enter length of Rectangle 2: \"))\n",
    "w2 = int(input(\"Enter width of Rectangle 2: \"))\n",
    "r1 = Rectangle(l1, w1)\n",
    "r2 = Rectangle(l2, w2)\n",
    "\n",
    "print(\"Area of Rectangle 1:\", r1.area())\n",
    "print(\"Area of Rectangle 2:\", r2.area())\n",
    "\n",
    "if r1 < r2:\n",
    "    print(\"Rectangle 1 has smaller area\")\n",
    "else:\n",
    "    print(\"Rectangle 1 does not have smaller area\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "70a92c2e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
