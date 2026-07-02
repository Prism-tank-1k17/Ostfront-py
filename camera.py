import ctypes
import sdl2
from sdl2 import sdlimage
from sdl2 import sdlttf, SDL_QueryTexture, SDL_FRect, SDL_FPoint, SDL_Color
from vector2d import Vector2D

class GeneralRect:
    """
    封装一个通用的矩形,用于与SDL图形库的矩形对接
    """

    def __init__(self, x=0, y=0, w=0, h=0):
        self.x = x
        self.y = y
        self.w = w
        self.h = h


class Camera:
    def __init__(self, renderer: sdl2.SDL_Renderer, font: sdlttf.TTF_Font):
        self._position: Vector2D = Vector2D(x=0, y=0)  # 摄像机的绝对坐标
        self._renderer: sdl2.SDL_Renderer = renderer  # SDL渲染器
        self._font: sdlttf.TTF_Font = font

    def get_position(self) -> Vector2D:
        return self._position

    def set_position(self, position: Vector2D):
        self._position = position

    def string_to_texture(self, src: str,
                          color: sdl2.SDL_Color = sdl2.SDL_Color(255, 255, 255,
                                                                 255)) -> sdl2.SDL_Texture:  # 字符串转纹理素材. 注意::运行时动态调用产生的 Texture 一定要手动释放
        surface: sdl2.SDL_Surface = sdlttf.TTF_RenderUTF8_Blended(self._font, src.encode("utf-8"), color)
        texture: sdl2.SDL_Texture = sdl2.SDL_CreateTextureFromSurface(self._renderer, surface)
        sdl2.SDL_FreeSurface(surface)
        return texture

    # 封装渲染接口

    def src_render_texture(self, texture: sdlimage.SDL_Texture, rect_src: GeneralRect, rect_dst: GeneralRect,  # 直接的调用接口
                           angle: float = 0, center: Vector2D = None):

        rect_dst_win: sdl2.SDL_FRect = sdl2.SDL_FRect(x=rect_dst.x, y=rect_dst.y, w=rect_dst.w, h=rect_dst.h)
        rect_dst_win.x -= self._position.x
        rect_dst_win.y -= self._position.y

        sdlr_rect_src: sdl2.SDL_Rect = None
        if (rect_src is not None):
            sdl2.SDL_Rect(rect_src.x, rect_src.y, rect_src.w, rect_src.h)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture,
                               ctypes.byref(sdlr_rect_src) if (sdlr_rect_src is not None) else None,
                               ctypes.byref(rect_dst_win), angle, center, sdl2.SDL_FLIP_NONE)

    def render_texture(self, texture: sdl2.SDL_Texture, position: Vector2D, angle: float = 0,
                       center: Vector2D = None):  # 拥有更简洁的参数列表
        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(texture, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x - self._position.x,
                                        position.y - self._position.y,
                                        w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    def render_texture_central(self, texture: sdl2.SDL_Texture, position: Vector2D, angle: float = 0,
                               center: Vector2D = None):  # 将位置作为渲染中心而非左上角
        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(texture, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x - self._position.x - w.value / 2,
                                        position.y - self._position.y - h.value / 2, w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    def src_render_UI(self, texture: sdlimage.SDL_Texture, rect_src: GeneralRect, rect_dst: GeneralRect,  # 直接的调用接口
                      angle: float = 0, center: Vector2D = None):

        rect_dst_win: sdl2.SDL_FRect = sdl2.SDL_FRect(x=rect_dst.x, y=rect_dst.y, w=rect_dst.w, h=rect_dst.h)

        sdlr_rect_src: sdl2.SDL_Rect = None
        if (rect_src is not None):
            sdl2.SDL_Rect(rect_src.x, rect_src.y, rect_src.w, rect_src.h)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture,
                               ctypes.byref(sdlr_rect_src) if (sdlr_rect_src is not None) else None,
                               ctypes.byref(rect_dst_win), angle, center, sdl2.SDL_FLIP_NONE)

    def render_UI(self, texture: sdl2.SDL_Texture, position: Vector2D, angle: float = 0,
                  center: Vector2D = None):  # 拥有更简洁的参数列表
        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(texture, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x, position.y, w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    def render_UI_central(self, texture: sdl2.SDL_Texture, position: Vector2D, angle: float = 0,
                          center: Vector2D = None):  # 将位置作为渲染中心而非左上角
        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(texture, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x - w.value / 2, position.y - h.value / 2, w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, texture, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    def render_string_UI(self, src: str, position: Vector2D, color: sdl2.SDL_Color = SDL_Color(255, 255, 255, 255),
                         angle: float = 0, center: Vector2D = None):
        w = ctypes.c_int()
        h = ctypes.c_int()

        tex: sdl2.SDL_Texture = self.string_to_texture(src, color)

        sdl2.SDL_QueryTexture(tex, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x, position.y, w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, tex, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    def render_string_UI_central(self, position: Vector2D, src: str,
                                 color: sdl2.SDL_Color = SDL_Color(255, 255, 255, 255),
                                 angle: float = 0, center: Vector2D = None):
        w = ctypes.c_int()
        h = ctypes.c_int()

        tex: sdl2.SDL_Texture = self.string_to_texture(src, color)

        SDL_QueryTexture(tex, None, None, ctypes.byref(w), ctypes.byref(h))

        rect_dst: SDL_FRect = SDL_FRect(position.x - w.value / 2, position.y - h.value / 2, w.value, h.value)

        if (center is not None):
            center = SDL_FPoint(center.x, center.y)

        sdl2.SDL_RenderCopyExF(self._renderer, tex, None, ctypes.byref(rect_dst), angle,
                               center, sdl2.SDL_FLIP_NONE)

    """
    inline void render_UI(std::string src, const Vector2D& position,									//通过 string 渲染UI的一个重载, 有更简单的参数列表
        SDL_Color color={255,255,255,255},
        double angle = 0, const SDL_FPoint* center = nullptr) const {
    
        int w, h;
    
        SDL_Texture* tex = stringToTexture(src, color);
    
        SDL_QueryTexture(tex, nullptr, nullptr, &w, &h);
    
        SDL_FRect rect_dst;
        rect_dst.w = w;
        rect_dst.h = h;
        rect_dst.x = position.x;
        rect_dst.y = position.y;
    
        rect_dst.x += offset.x;
        rect_dst.y += offset.y;
    
        SDL_RenderCopyExF(renderer, tex, nullptr, &rect_dst, angle, center, SDL_RendererFlip::SDL_FLIP_NONE);
    
        SDL_DestroyTexture(tex);																//手动释放运行时创建的 Texture
    }
    """


"""
class Camera {																							//摄像机类, 用于 [绝对坐标] 与 [视窗坐标] 的转换, 同时作为绘图时的统一接口
public:
	/*各种渲染接口*/
	inline void render_UI_central(std::string src, const Vector2D& position,							//通过字符串渲染以 position 作为几何中心UI
		SDL_Color color = { 255,255,255,255 }, 
		double angle = 0, const SDL_FPoint* center = nullptr) const {

		SDL_Texture* tex = stringToTexture(src, color);

		int w, h;
		SDL_QueryTexture(tex, nullptr, nullptr, &w, &h);
		SDL_FRect rect_dst;
		rect_dst.w = w;
		rect_dst.h = h;
		rect_dst.x = position.x - ((float)w / 2.0f);
		rect_dst.y = position.y - ((float)h / 2.0f);

		rect_dst.x += offset.x;
		rect_dst.y += offset.y;

		SDL_RenderCopyExF(renderer, tex, nullptr, &rect_dst, angle, center, SDL_RendererFlip::SDL_FLIP_NONE);

		SDL_DestroyTexture(tex);
	}

	inline SDL_Texture* stringToTexture(std::string src, SDL_Color color = { 255,255,255,255 }) const {	//字符串转纹理素材. 注意::运行时动态调用产生的 Texture 一定要手动释放
		SDL_Surface* surface = TTF_RenderUTF8_Blended(font, src.c_str(), color);
		SDL_Texture* texture = SDL_CreateTextureFromSurface(renderer, surface);
		SDL_FreeSurface(surface);
		return texture;
	}
};
"""
