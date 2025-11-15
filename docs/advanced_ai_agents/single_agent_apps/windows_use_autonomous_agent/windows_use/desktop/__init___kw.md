# __init__.py - Keywords

**File:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/desktop/__init__.py`

**Total Keywords:** 203


## A

### `App`
- **Occurrences:** 7
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `AppID`
- **Occurrences:** 5
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)

### `Application`
- **Occurrences:** 2
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `AppsFolder`
- **Occurrences:** 1
- **Context:** `response,status=self.execute_command(f'Start-Process "shell:AppsFolder\\{appid}"')`
- **See:** [__init__.py docs](./__init___docs.md)

### `active_app`
- **Occurrences:** 3
- **Context:** `active_app,apps=(apps[0],apps[1:]) if len(apps)>0 else (None,[])`
- **See:** [__init__.py docs](./__init___docs.md)

### `annotate`
- **Occurrences:** 1
- **Context:** `annotated_screenshot=tree.annotate(tree_state.interactive_nodes)`
- **See:** [__init__.py docs](./__init___docs.md)

### `annotated_screenshot`
- **Occurrences:** 2
- **Context:** `annotated_screenshot=tree.annotate(tree_state.interactive_nodes)`
- **See:** [__init__.py docs](./__init___docs.md)

### `app`
- **Occurrences:** 7
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `app_name`
- **Occurrences:** 2
- **Context:** `app_name,_=matched_app`
- **See:** [__init__.py docs](./__init___docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `apps.append(App(name=element.Name, depth=depth, status=status,size=size))`
- **See:** [__init__.py docs](./__init___docs.md)

### `appid`
- **Occurrences:** 5
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)

### `application`
- **Occurrences:** 2
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `apps`
- **Occurrences:** 11
- **Context:** `apps=self.get_apps()`
- **See:** [__init__.py docs](./__init___docs.md)

### `apps_info`
- **Occurrences:** 2
- **Context:** `apps_info,_=self.execute_command(command)`
- **See:** [__init__.py docs](./__init___docs.md)

### `apps_map`
- **Occurrences:** 3
- **Context:** `apps_map=self.get_apps_from_start_menu()`
- **See:** [__init__.py docs](./__init___docs.md)

### `appsfolder`
- **Occurrences:** 1
- **Context:** `response,status=self.execute_command(f'Start-Process "shell:AppsFolder\\{appid}"')`
- **See:** [__init__.py docs](./__init___docs.md)

### `area`
- **Occurrences:** 2
- **Context:** `area=size.width*size.height`
- **See:** [__init__.py docs](./__init___docs.md)


## B

### `BoundingRectangle`
- **Occurrences:** 3
- **Context:** `taskbar_height=taskbar.BoundingRectangle.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `BytesIO`
- **Occurrences:** 2
- **Context:** `from io import BytesIO`
- **See:** [__init__.py docs](./__init___docs.md)

### `b64encode`
- **Occurrences:** 1
- **Context:** `img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')`
- **See:** [__init__.py docs](./__init___docs.md)

### `base64`
- **Occurrences:** 3
- **Context:** `import base64`
- **See:** [__init__.py docs](./__init___docs.md)

### `bool`
- **Occurrences:** 3
- **Context:** `def get_state(self,use_vision:bool=False)->DesktopState:`
- **See:** [__init__.py docs](./__init___docs.md)

### `boundingrectangle`
- **Occurrences:** 3
- **Context:** `taskbar_height=taskbar.BoundingRectangle.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `buffer`
- **Occurrences:** 3
- **Context:** `buffer=BytesIO()`
- **See:** [__init__.py docs](./__init___docs.md)

### `bytes`
- **Occurrences:** 1
- **Context:** `def screenshot_in_bytes(self,screenshot:PILImage)->bytes:`
- **See:** [__init__.py docs](./__init___docs.md)

### `bytesio`
- **Occurrences:** 2
- **Context:** `from io import BytesIO`
- **See:** [__init__.py docs](./__init___docs.md)


## C

### `CalledProcessError`
- **Occurrences:** 1
- **Context:** `except subprocess.CalledProcessError as e:`
- **See:** [__init__.py docs](./__init___docs.md)

### `Command`
- **Occurrences:** 5
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `Control`
- **Occurrences:** 11
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `ControlType`
- **Occurrences:** 4
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `ConvertTo`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `Csv`
- **Occurrences:** 3
- **Context:** `import csv`
- **See:** [__init__.py docs](./__init___docs.md)

### `calledprocesserror`
- **Occurrences:** 1
- **Context:** `except subprocess.CalledProcessError as e:`
- **See:** [__init__.py docs](./__init___docs.md)

### `capture_output`
- **Occurrences:** 1
- **Context:** `capture_output=True, check=True)`
- **See:** [__init__.py docs](./__init___docs.md)

### `check`
- **Occurrences:** 1
- **Context:** `capture_output=True, check=True)`
- **See:** [__init__.py docs](./__init___docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `class Desktop:`
- **See:** [__init__.py docs](./__init___docs.md)

### `command`
- **Occurrences:** 5
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `config`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.config import EXCLUDED_APPS`
- **See:** [__init__.py docs](./__init___docs.md)

### `continue`
- **Occurrences:** 1
- **Context:** `continue`
- **See:** [__init__.py docs](./__init___docs.md)

### `control`
- **Occurrences:** 11
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `controltype`
- **Occurrences:** 4
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `convertto`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `csv`
- **Occurrences:** 3
- **Context:** `import csv`
- **See:** [__init__.py docs](./__init___docs.md)


## D

### `Desktop`
- **Occurrences:** 6
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `DesktopState`
- **Occurrences:** 3
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `DictReader`
- **Occurrences:** 1
- **Context:** `reader=csv.DictReader(io.StringIO(apps_info))`
- **See:** [__init__.py docs](./__init___docs.md)

### `data`
- **Occurrences:** 1
- **Context:** `data_uri = f"data:image/png;base64,{img_base64}"`
- **See:** [__init__.py docs](./__init___docs.md)

### `data_uri`
- **Occurrences:** 2
- **Context:** `data_uri = f"data:image/png;base64,{img_base64}"`
- **See:** [__init__.py docs](./__init___docs.md)

### `decode`
- **Occurrences:** 3
- **Context:** `return (result.stdout.decode('latin1'),result.returncode)`
- **See:** [__init__.py docs](./__init___docs.md)

### `def`
- **Occurrences:** 14
- **Context:** `def __init__(self):`
- **See:** [__init__.py docs](./__init___docs.md)

### `depth`
- **Occurrences:** 3
- **Context:** `for depth, element in enumerate(elements):`
- **See:** [__init__.py docs](./__init___docs.md)

### `desktop`
- **Occurrences:** 6
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `desktop_state`
- **Occurrences:** 3
- **Context:** `self.desktop_state=None`
- **See:** [__init__.py docs](./__init___docs.md)

### `desktopstate`
- **Occurrences:** 3
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `dict`
- **Occurrences:** 1
- **Context:** `def get_apps_from_start_menu(self)->dict[str,str]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `dictreader`
- **Occurrences:** 1
- **Context:** `reader=csv.DictReader(io.StringIO(apps_info))`
- **See:** [__init__.py docs](./__init___docs.md)


## E

### `EXCLUDED_APPS`
- **Occurrences:** 2
- **Context:** `from windows_use.desktop.config import EXCLUDED_APPS`
- **See:** [__init__.py docs](./__init___docs.md)

### `Error`
- **Occurrences:** 1
- **Context:** `print(f"Error: {ex}")`
- **See:** [__init__.py docs](./__init___docs.md)

### `Exception`
- **Occurrences:** 1
- **Context:** `except Exception as ex:`
- **See:** [__init__.py docs](./__init___docs.md)

### `element`
- **Occurrences:** 10
- **Context:** `def is_overlay_app(self,element:Control) -> bool:`
- **See:** [__init__.py docs](./__init___docs.md)

### `elements`
- **Occurrences:** 2
- **Context:** `elements = desktop.GetChildren()`
- **See:** [__init__.py docs](./__init___docs.md)

### `endswith`
- **Occurrences:** 1
- **Context:** `if name.endswith('.exe'):`
- **See:** [__init__.py docs](./__init___docs.md)

### `enumerate`
- **Occurrences:** 1
- **Context:** `for depth, element in enumerate(elements):`
- **See:** [__init__.py docs](./__init___docs.md)

### `error`
- **Occurrences:** 1
- **Context:** `print(f"Error: {ex}")`
- **See:** [__init__.py docs](./__init___docs.md)

### `except`
- **Occurrences:** 2
- **Context:** `except subprocess.CalledProcessError as e:`
- **See:** [__init__.py docs](./__init___docs.md)

### `exception`
- **Occurrences:** 1
- **Context:** `except Exception as ex:`
- **See:** [__init__.py docs](./__init___docs.md)

### `excluded_apps`
- **Occurrences:** 2
- **Context:** `from windows_use.desktop.config import EXCLUDED_APPS`
- **See:** [__init__.py docs](./__init___docs.md)

### `exe`
- **Occurrences:** 1
- **Context:** `if name.endswith('.exe'):`
- **See:** [__init__.py docs](./__init___docs.md)

### `execute_command`
- **Occurrences:** 4
- **Context:** `apps_info,_=self.execute_command(command)`
- **See:** [__init__.py docs](./__init___docs.md)

### `extractone`
- **Occurrences:** 1
- **Context:** `matched_app=process.extractOne(name,apps_map.keys())`
- **See:** [__init__.py docs](./__init___docs.md)


## F

### `float`
- **Occurrences:** 1
- **Context:** `def get_screenshot(self,scale:float=0.7)->Image:`
- **See:** [__init__.py docs](./__init___docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `screenshot.save(buffer,format='PNG')`
- **See:** [__init__.py docs](./__init___docs.md)

### `found`
- **Occurrences:** 2
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `fuzzywuzzy`
- **Occurrences:** 1
- **Context:** `from fuzzywuzzy import process`
- **See:** [__init__.py docs](./__init___docs.md)


## G

### `Get`
- **Occurrences:** 5
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `GetChildren`
- **Occurrences:** 2
- **Context:** `no_children = len(element.GetChildren()) == 0`
- **See:** [__init__.py docs](./__init___docs.md)

### `GetFirstChildControl`
- **Occurrences:** 1
- **Context:** `taskbar=root.GetFirstChildControl()`
- **See:** [__init__.py docs](./__init___docs.md)

### `GetFocusedControl`
- **Occurrences:** 2
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `GetRootControl`
- **Occurrences:** 3
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `GetScreenSize`
- **Occurrences:** 2
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `get`
- **Occurrences:** 5
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_app_size`
- **Occurrences:** 3
- **Context:** `def get_app_size(self,control:Control):`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_app_status`
- **Occurrences:** 3
- **Context:** `def get_app_status(self,control:Control)->str:`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_apps`
- **Occurrences:** 2
- **Context:** `apps=self.get_apps()`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_apps_from_start_menu`
- **Occurrences:** 2
- **Context:** `def get_apps_from_start_menu(self)->dict[str,str]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_element_under_cursor`
- **Occurrences:** 1
- **Context:** `def get_element_under_cursor(self)->Control:`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_screenshot`
- **Occurrences:** 1
- **Context:** `def get_screenshot(self,scale:float=0.7)->Image:`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_state`
- **Occurrences:** 2
- **Context:** `def get_state(self,use_vision:bool=False)->DesktopState:`
- **See:** [__init__.py docs](./__init___docs.md)

### `get_taskbar`
- **Occurrences:** 2
- **Context:** `def get_taskbar(self)->Control:`
- **See:** [__init__.py docs](./__init___docs.md)

### `getchildren`
- **Occurrences:** 2
- **Context:** `no_children = len(element.GetChildren()) == 0`
- **See:** [__init__.py docs](./__init___docs.md)

### `getfirstchildcontrol`
- **Occurrences:** 1
- **Context:** `taskbar=root.GetFirstChildControl()`
- **See:** [__init__.py docs](./__init___docs.md)

### `getfocusedcontrol`
- **Occurrences:** 2
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `getrootcontrol`
- **Occurrences:** 3
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `getscreensize`
- **Occurrences:** 2
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `getvalue`
- **Occurrences:** 1
- **Context:** `img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')`
- **See:** [__init__.py docs](./__init___docs.md)


## H

### `height`
- **Occurrences:** 7
- **Context:** `taskbar_height=taskbar.BoundingRectangle.height()`
- **See:** [__init__.py docs](./__init___docs.md)


## I

### `Image`
- **Occurrences:** 6
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `image`
- **Occurrences:** 6
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `img_base64`
- **Occurrences:** 2
- **Context:** `img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')`
- **See:** [__init__.py docs](./__init___docs.md)

### `int`
- **Occurrences:** 1
- **Context:** `def execute_command(self,command:str)->tuple[str,int]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `interactive_nodes`
- **Occurrences:** 1
- **Context:** `annotated_screenshot=tree.annotate(tree_state.interactive_nodes)`
- **See:** [__init__.py docs](./__init___docs.md)

### `is_app_visible`
- **Occurrences:** 1
- **Context:** `def is_app_visible(self,app)->bool:`
- **See:** [__init__.py docs](./__init___docs.md)

### `is_minimized`
- **Occurrences:** 2
- **Context:** `is_minimized=self.get_app_status(app)!='Minimized'`
- **See:** [__init__.py docs](./__init___docs.md)

### `is_name`
- **Occurrences:** 2
- **Context:** `is_name = "Overlay" in element.Name.strip()`
- **See:** [__init__.py docs](./__init___docs.md)

### `is_overlay`
- **Occurrences:** 2
- **Context:** `is_overlay=self.is_overlay_app(app)`
- **See:** [__init__.py docs](./__init___docs.md)

### `is_overlay_app`
- **Occurrences:** 3
- **Context:** `is_overlay=self.is_overlay_app(app)`
- **See:** [__init__.py docs](./__init___docs.md)

### `isempty`
- **Occurrences:** 2
- **Context:** `if window.isempty():`
- **See:** [__init__.py docs](./__init___docs.md)


## K

### `keys`
- **Occurrences:** 1
- **Context:** `matched_app=process.extractOne(name,apps_map.keys())`
- **See:** [__init__.py docs](./__init___docs.md)


## L

### `LANCZOS`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `lanczos`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `latin1`
- **Occurrences:** 2
- **Context:** `return (result.stdout.decode('latin1'),result.returncode)`
- **See:** [__init__.py docs](./__init___docs.md)

### `launch_app`
- **Occurrences:** 1
- **Context:** `def launch_app(self,name:str):`
- **See:** [__init__.py docs](./__init___docs.md)

### `len`
- **Occurrences:** 2
- **Context:** `active_app,apps=(apps[0],apps[1:]) if len(apps)>0 else (None,[])`
- **See:** [__init__.py docs](./__init___docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `def get_apps(self) -> list[App]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `lower`
- **Occurrences:** 1
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)


## M

### `Maximized`
- **Occurrences:** 1
- **Context:** `return "Maximized"`
- **See:** [__init__.py docs](./__init___docs.md)

### `Minimized`
- **Occurrences:** 2
- **Context:** `return "Minimized"`
- **See:** [__init__.py docs](./__init___docs.md)

### `matched_app`
- **Occurrences:** 3
- **Context:** `matched_app=process.extractOne(name,apps_map.keys())`
- **See:** [__init__.py docs](./__init___docs.md)

### `maximized`
- **Occurrences:** 1
- **Context:** `return "Maximized"`
- **See:** [__init__.py docs](./__init___docs.md)

### `menu`
- **Occurrences:** 2
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `minimized`
- **Occurrences:** 2
- **Context:** `return "Minimized"`
- **See:** [__init__.py docs](./__init___docs.md)


## N

### `Name`
- **Occurrences:** 10
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)

### `NoTypeInformation`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `Normal`
- **Occurrences:** 1
- **Context:** `return "Normal"`
- **See:** [__init__.py docs](./__init___docs.md)

### `name`
- **Occurrences:** 10
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)

### `no_children`
- **Occurrences:** 2
- **Context:** `no_children = len(element.GetChildren()) == 0`
- **See:** [__init__.py docs](./__init___docs.md)

### `normal`
- **Occurrences:** 1
- **Context:** `return "Normal"`
- **See:** [__init__.py docs](./__init___docs.md)

### `not`
- **Occurrences:** 3
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `notypeinformation`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)


## O

### `Overlay`
- **Occurrences:** 1
- **Context:** `is_name = "Overlay" in element.Name.strip()`
- **See:** [__init__.py docs](./__init___docs.md)

### `overlay`
- **Occurrences:** 1
- **Context:** `is_name = "Overlay" in element.Name.strip()`
- **See:** [__init__.py docs](./__init___docs.md)


## P

### `PIL`
- **Occurrences:** 2
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `PIL.Image`
- **Occurrences:** 1
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `PILImage`
- **Occurrences:** 2
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `PNG`
- **Occurrences:** 2
- **Context:** `screenshot.save(buffer,format='PNG')`
- **See:** [__init__.py docs](./__init___docs.md)

### `PaneControl`
- **Occurrences:** 1
- **Context:** `if element.ControlType in [ControlType.WindowControl, ControlType.PaneControl]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `Process`
- **Occurrences:** 4
- **Context:** `from fuzzywuzzy import process`
- **See:** [__init__.py docs](./__init___docs.md)

### `panecontrol`
- **Occurrences:** 1
- **Context:** `if element.ControlType in [ControlType.WindowControl, ControlType.PaneControl]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `pil`
- **Occurrences:** 2
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `pilimage`
- **Occurrences:** 2
- **Context:** `from PIL.Image import Image as PILImage`
- **See:** [__init__.py docs](./__init___docs.md)

### `png`
- **Occurrences:** 2
- **Context:** `screenshot.save(buffer,format='PNG')`
- **See:** [__init__.py docs](./__init___docs.md)

### `powershell`
- **Occurrences:** 1
- **Context:** `result = subprocess.run(['powershell', '-Command']+command.split(),`
- **See:** [__init__.py docs](./__init___docs.md)

### `print`
- **Occurrences:** 1
- **Context:** `print(f"Error: {ex}")`
- **See:** [__init__.py docs](./__init___docs.md)

### `process`
- **Occurrences:** 4
- **Context:** `from fuzzywuzzy import process`
- **See:** [__init__.py docs](./__init___docs.md)

### `pyautogui`
- **Occurrences:** 2
- **Context:** `import pyautogui`
- **See:** [__init__.py docs](./__init___docs.md)


## R

### `Resampling`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `reader`
- **Occurrences:** 2
- **Context:** `reader=csv.DictReader(io.StringIO(apps_info))`
- **See:** [__init__.py docs](./__init___docs.md)

### `resample`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `resampling`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `response`
- **Occurrences:** 3
- **Context:** `response,status=self.execute_command(f'Start-Process "{appid}"')`
- **See:** [__init__.py docs](./__init___docs.md)

### `result`
- **Occurrences:** 3
- **Context:** `result = subprocess.run(['powershell', '-Command']+command.split(),`
- **See:** [__init__.py docs](./__init___docs.md)

### `returncode`
- **Occurrences:** 2
- **Context:** `return (result.stdout.decode('latin1'),result.returncode)`
- **See:** [__init__.py docs](./__init___docs.md)

### `root`
- **Occurrences:** 2
- **Context:** `root=GetRootControl()`
- **See:** [__init__.py docs](./__init___docs.md)

### `row`
- **Occurrences:** 3
- **Context:** `return {row.get('Name').lower():row.get('AppID') for row in reader}`
- **See:** [__init__.py docs](./__init___docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `result = subprocess.run(['powershell', '-Command']+command.split(),`
- **See:** [__init__.py docs](./__init___docs.md)


## S

### `Size`
- **Occurrences:** 12
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `Start`
- **Occurrences:** 4
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `StartApps`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `StringIO`
- **Occurrences:** 1
- **Context:** `reader=csv.DictReader(io.StringIO(apps_info))`
- **See:** [__init__.py docs](./__init___docs.md)

### `save`
- **Occurrences:** 1
- **Context:** `screenshot.save(buffer,format='PNG')`
- **See:** [__init__.py docs](./__init___docs.md)

### `scale`
- **Occurrences:** 3
- **Context:** `def get_screenshot(self,scale:float=0.7)->Image:`
- **See:** [__init__.py docs](./__init___docs.md)

### `screen_height`
- **Occurrences:** 2
- **Context:** `screen_width, screen_height = GetScreenSize()`
- **See:** [__init__.py docs](./__init___docs.md)

### `screen_width`
- **Occurrences:** 2
- **Context:** `screen_width, screen_height = GetScreenSize()`
- **See:** [__init__.py docs](./__init___docs.md)

### `screenshot`
- **Occurrences:** 12
- **Context:** `screenshot=self.screenshot_in_bytes(annotated_screenshot)`
- **See:** [__init__.py docs](./__init___docs.md)

### `screenshot_in_bytes`
- **Occurrences:** 2
- **Context:** `screenshot=self.screenshot_in_bytes(annotated_screenshot)`
- **See:** [__init__.py docs](./__init___docs.md)

### `self`
- **Occurrences:** 31
- **Context:** `def __init__(self):`
- **See:** [__init__.py docs](./__init___docs.md)

### `shell`
- **Occurrences:** 1
- **Context:** `response,status=self.execute_command(f'Start-Process "shell:AppsFolder\\{appid}"')`
- **See:** [__init__.py docs](./__init___docs.md)

### `size`
- **Occurrences:** 12
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `sleep`
- **Occurrences:** 2
- **Context:** `from time import sleep`
- **See:** [__init__.py docs](./__init___docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `result = subprocess.run(['powershell', '-Command']+command.split(),`
- **See:** [__init__.py docs](./__init___docs.md)

### `start`
- **Occurrences:** 4
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `startapps`
- **Occurrences:** 1
- **Context:** `command='Get-StartApps | ConvertTo-Csv -NoTypeInformation'`
- **See:** [__init__.py docs](./__init___docs.md)

### `status`
- **Occurrences:** 6
- **Context:** `response,status=self.execute_command(f'Start-Process "{appid}"')`
- **See:** [__init__.py docs](./__init___docs.md)

### `stdout`
- **Occurrences:** 2
- **Context:** `return (result.stdout.decode('latin1'),result.returncode)`
- **See:** [__init__.py docs](./__init___docs.md)

### `str`
- **Occurrences:** 6
- **Context:** `def get_app_status(self,control:Control)->str:`
- **See:** [__init__.py docs](./__init___docs.md)

### `stringio`
- **Occurrences:** 1
- **Context:** `reader=csv.DictReader(io.StringIO(apps_info))`
- **See:** [__init__.py docs](./__init___docs.md)

### `strip`
- **Occurrences:** 1
- **Context:** `is_name = "Overlay" in element.Name.strip()`
- **See:** [__init__.py docs](./__init___docs.md)

### `subprocess`
- **Occurrences:** 3
- **Context:** `import subprocess`
- **See:** [__init__.py docs](./__init___docs.md)


## T

### `Tree`
- **Occurrences:** 6
- **Context:** `from windows_use.tree import Tree`
- **See:** [__init__.py docs](./__init___docs.md)

### `taskbar`
- **Occurrences:** 4
- **Context:** `taskbar=root.GetFirstChildControl()`
- **See:** [__init__.py docs](./__init___docs.md)

### `taskbar_height`
- **Occurrences:** 2
- **Context:** `taskbar_height=taskbar.BoundingRectangle.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `thumbnail`
- **Occurrences:** 1
- **Context:** `screenshot.thumbnail(size=size, resample=Image.Resampling.LANCZOS)`
- **See:** [__init__.py docs](./__init___docs.md)

### `time`
- **Occurrences:** 1
- **Context:** `from time import sleep`
- **See:** [__init__.py docs](./__init___docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `return (f'Application {name.title()} not found in start menu.',1)`
- **See:** [__init__.py docs](./__init___docs.md)

### `tree`
- **Occurrences:** 6
- **Context:** `from windows_use.tree import Tree`
- **See:** [__init__.py docs](./__init___docs.md)

### `tree_state`
- **Occurrences:** 4
- **Context:** `tree_state=tree.get_state()`
- **See:** [__init__.py docs](./__init___docs.md)

### `try`
- **Occurrences:** 2
- **Context:** `try:`
- **See:** [__init__.py docs](./__init___docs.md)

### `tuple`
- **Occurrences:** 1
- **Context:** `def execute_command(self,command:str)->tuple[str,int]:`
- **See:** [__init__.py docs](./__init___docs.md)


## U

### `uiautomation`
- **Occurrences:** 1
- **Context:** `from uiautomation import GetScreenSize, Control, GetRootControl, ControlType, GetFocusedControl`
- **See:** [__init__.py docs](./__init___docs.md)

### `use_vision`
- **Occurrences:** 2
- **Context:** `def get_state(self,use_vision:bool=False)->DesktopState:`
- **See:** [__init__.py docs](./__init___docs.md)

### `utf`
- **Occurrences:** 1
- **Context:** `img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')`
- **See:** [__init__.py docs](./__init___docs.md)


## V

### `views`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)


## W

### `WindowControl`
- **Occurrences:** 1
- **Context:** `if element.ControlType in [ControlType.WindowControl, ControlType.PaneControl]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `width`
- **Occurrences:** 6
- **Context:** `window_width,window_height=window.width(),window.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `window`
- **Occurrences:** 8
- **Context:** `window = control.BoundingRectangle`
- **See:** [__init__.py docs](./__init___docs.md)

### `window_height`
- **Occurrences:** 2
- **Context:** `window_width,window_height=window.width(),window.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `window_width`
- **Occurrences:** 2
- **Context:** `window_width,window_height=window.width(),window.height()`
- **See:** [__init__.py docs](./__init___docs.md)

### `windowcontrol`
- **Occurrences:** 1
- **Context:** `if element.ControlType in [ControlType.WindowControl, ControlType.PaneControl]:`
- **See:** [__init__.py docs](./__init___docs.md)

### `windows_use`
- **Occurrences:** 3
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `windows_use.desktop.config`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.config import EXCLUDED_APPS`
- **See:** [__init__.py docs](./__init___docs.md)

### `windows_use.desktop.views`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop.views import DesktopState,App,Size`
- **See:** [__init__.py docs](./__init___docs.md)

### `windows_use.tree`
- **Occurrences:** 1
- **Context:** `from windows_use.tree import Tree`
- **See:** [__init__.py docs](./__init___docs.md)


## _

### `__init__`
- **Occurrences:** 1
- **Context:** `def __init__(self):`
- **See:** [__init__.py docs](./__init___docs.md)

