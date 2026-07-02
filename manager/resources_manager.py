from pathlib import Path

import sdl2
import sdl2.sdlmixer
import sdl2.sdlimage

from . import manager_meta

class ResourcesManager(metaclass=manager_meta.ManagerMeta):
    def __init__(self):
        self._texture_pool:dict[str,sdl2.SDL_Texture] = {}
        self._atlas_pool:dict[str,list[sdl2.SDL_Texture]] = {}
        self._audio_pool:dict[str,sdl2.sdlmixer.Mix_Chunk] = {}

    def load(self, renderer:sdl2.SDL_Renderer):
        """资源加载主函数"""
        print("resource on loading...")

        # 遍历资源根目录
        base_path = Path("resources")
        for entry in base_path.iterdir():
            if entry.is_file():
                # 处理独立资源文件
                self._process_file(entry, renderer)
            else:
                # 处理动画图集目录
                self._process_directory(entry, renderer)

        print(f"resource loading accomplished,PNG:: {len(self._texture_pool)},ANM:: {len(self._atlas_pool)},MP3:: {len(self._audio_pool)}")

    def _process_file(self, path: Path, renderer):
        """处理单个资源文件"""
        try:
            if path.suffix == ".png":
                # 加载纹理资源
                texture = sdl2.sdlimage.IMG_LoadTexture(renderer, str(path).encode("utf-8"))  # 需替换为实际加载函数
                key = path.stem
                self._texture_pool[key] = texture
                print(f"PNG detected:: {key}")

            elif path.suffix == ".mp3":
                # 加载音频资源
                audio = sdl2.sdlmixer.Mix_LoadWAV(str(path).encode("utf-8"))  # 需替换为实际加载函数
                key = path.stem
                self._audio_pool[key] = audio
                print(f"MP3 detected:: {key}")

        except Exception as e:
            print(f"Error processing {path}: {str(e)}")

    def _process_directory(self, path: Path, renderer):
        """处理动画图集目录"""
        atlas :list[sdl2.SDL_Texture]=[]
        dir_name = path.stem

        # 遍历目录内所有PNG文件
        for png_file in path.glob("*.png"):
            try:
                texture = sdl2.sdlimage.IMG_LoadTexture(renderer, str(png_file).encode("utf-8"))
                atlas.append(texture)  # 需实现Atlas类的方法
            except Exception as e:
                print(f"Error loading texture {png_file}: {str(e)}")

        self._atlas_pool[dir_name] = atlas
        print(f"ANM detected:: {dir_name}")

    def find_texture(self, name:str):
        return self._texture_pool[name]

    def find_atlas(self, name:str):
        return self._atlas_pool[name]

    def find_audio(self, name:str):
        return self._audio_pool[name]