import pygame
import os
import ast
# f = input("File name: ")
SAVE_FILE = "level1.txt"
editMode = False
def run_event_processing():
    global editMode
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            return 0,0,'Q'
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_F1:
                editMode = not editMode
                print(f"editMode {editMode}")
        if event.type == pygame.MOUSEBUTTONDOWN and editMode:
            if event.button == 1:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if (mouse_x, mouse_y) in menu_zone:
                    ...
                    #if coor in button of menu do something

                x, y = pygame.mouse.get_pos()
                m_type = 'D'
                return x, y, m_type


        if event.type == pygame.BUTTON_WHEELUP:
            ...

        if event.type == pygame.MOUSEBUTTONUP and editMode:
            if event.button == 1:
                x, y = pygame.mouse.get_pos()
                m_type = 'U'
                return x, y, m_type


def draw_map(gamewindow, background, list_of_roads):
    gamewindow.fill(background)
    # draw fon
    # while for objects road - rect
    for r in list_of_roads:
        pygame.draw.rect(gamewindow, (162, 162, 162), r, 0)

def save_map(list_of_roads):
    with open(SAVE_FILE, "w", encoding="utf-8") as file:
        for rect in list_of_roads:
            file.write(str([rect.x, rect.y, rect.width, rect.height]))

def load_map(level_file):
    list_of_roads = []
    if not os.path.exists(level_file):
        print("Файл збереження не знайдено")
        return list_of_roads

    with open(level_file, "r", encoding="utf-8") as file:
        data = file.read()
        result = ast.literal_eval("[" + data.replace("][", "],[") + "]")
        for i in result:
            list_of_roads.append(pygame.Rect(i))
    return list_of_roads

def main():
    # draw fon - picture
    # def for save road in file


    # def for read road from file
    # add editor mode for key F2
    list_of_roads = load_map(SAVE_FILE)

    pygame.init()
    FON_BLUE = (0, 129 , 0)
    pygame.display.set_caption("TD")
    gamewindow = pygame.display.set_mode((1100, 800))

    cur_x = 0
    cur_y = 0
    while True:
        mouse_result = run_event_processing()

        if not mouse_result is None:

            x, y, m_type = (mouse_result[0]//10)*10, (mouse_result[1]//10)*10, mouse_result[2]
            if m_type == 'D':
                cur_x = x
                cur_y = y
            elif m_type == 'Q':
                save_map(list_of_roads)
                pygame.quit()
                quit()

            else:
                if cur_x > x:
                    cur_x, x = x, cur_x
                if cur_y > y:
                    cur_y, y = y, cur_y
                if x-cur_x ==0 and y-cur_y == 0:
                    pass
                else:
                    new_rect = pygame.Rect(cur_x,cur_y, x-cur_x,y-cur_y)
                    list_of_roads.append(new_rect)

                cur_x = 0
                cur_y = 0

        draw_map(gamewindow, FON_BLUE,list_of_roads)

        pygame.display.flip()

menu_zone = [(900,0), (1100,1000)]

if __name__ == "__main__":
    main()
