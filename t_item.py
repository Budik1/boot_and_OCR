import find_img
import tools

'img/default/kv/result_round/p/2026-11-30 08-07-49.png' 'p1'
'img/default/kv/result_round/p/2026-11-27 09-00-16.png' 'p2'
'img/default/kv/result_round/p/2026-11-30 07-47-37.png' 'p3'
'img/default/kv/result_round/p/2026-11-30 19-34-35.png' 'p4'
'img/default/kv/result_round/p/2026-11-26 10-49-57.png' 'p5'

tools.img_processing.crop_shoulder_straps(
    name_to_save='img/default/kv/result_round/loot/p1.png',
    name_open='img/default/kv/result_round/p/2026-11-30 08-07-49.png',
    shift_left=71,
    shift_upper=238,
    shift_right=80,
    shift_lower=80

)