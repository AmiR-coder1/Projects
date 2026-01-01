from obstacles import QuestionBox

def handle_collision_screen(mario, obj, camera_x, zoom, gifts):
    m_rect = mario.get_screen_rect(camera_x, zoom)
    o_rect = obj.get_screen_rect(camera_x, zoom)

    if not m_rect.colliderect(o_rect):
        return

    dx = m_rect.centerx - o_rect.centerx
    dy = m_rect.centery - o_rect.centery

    combined_half_widths = (m_rect.width + o_rect.width) // 2
    combined_half_heights = (m_rect.height + o_rect.height) // 2

    overlap_x = combined_half_widths - abs(dx)
    overlap_y = combined_half_heights - abs(dy)

    if overlap_x < overlap_y:
        if dx > 0:
            mario.world_x = obj.world_x + obj.image.get_width()
        else:
            mario.world_x = obj.world_x - mario.width
        mario.velocity_x = 0
    else:
        if dy > 0:
           
            mario.world_y = obj.world_y + obj.image.get_height()
            mario.velocity_y = 0

        else:
    
            mario.world_y = obj.world_y - mario.height
            mario.velocity_y = 0
            mario.on_ground = True


        if isinstance(obj, QuestionBox) and dy > 0 and not obj.hit:
            gift = obj.release_gift()
            if gift:
                gifts.add(gift)
                from gifts import Gift
                if isinstance(gift, Gift):
                    mario.score += 10



def handle_mario_enemy_collision(mario, enemy, camera_x, zoom):
    m_rect = mario.get_screen_rect(camera_x, zoom)
    e_rect = enemy.get_screen_rect(camera_x, zoom)

    if not m_rect.colliderect(e_rect):
        return None


    vertical_overlap = m_rect.bottom - e_rect.top
    horizontal_overlap = min(m_rect.right, e_rect.right) - max(m_rect.left, e_rect.left)

    if mario.velocity_y > 0 and 0 <= vertical_overlap <= 15 and horizontal_overlap > 5:
        return "stomp"
    else:
        return "hit"

