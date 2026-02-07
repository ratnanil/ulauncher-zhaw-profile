from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.OpenUrlAction import OpenUrlAction


class ZhawProfileExtension(Extension):
    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())


class KeywordQueryEventListener(EventListener):
    def on_event(self, event, extension):
        lang = extension.preferences.get("lang", "DE")
        if lang == "EN":
            base_url = "https://www.zhaw.ch/en/about-us/person/"
        else:
            base_url = "https://www.zhaw.ch/de/ueber-uns/person/"

        query = (event.get_argument() or "").strip().lower()
        if query:
            url = base_url + query
            return RenderResultListAction([
                ExtensionResultItem(
                    icon="images/icon.png",
                    name="ZHAW Profile – " + query,
                    description="Open " + url,
                    on_enter=OpenUrlAction(url),
                )
            ])
        return RenderResultListAction([
            ExtensionResultItem(
                icon="images/icon.png",
                name="Type a shortname, e.g. 'rata'",
                description="Opens the ZHAW profile for that person",
                on_enter=None,
            )
        ])


if __name__ == "__main__":
    ZhawProfileExtension().run()
