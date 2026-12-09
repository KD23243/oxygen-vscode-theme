"""Generates the Oxygen VS Code colour themes from the Oxygen UI brand palette.

Colours come from packages/oxygen-ui/src/styles/Themes/DefaultTheme.ts (BrandColors, StatusColors).
Run: python3 build.py
"""
import json
from pathlib import Path

# Oxygen UI BrandColors
signal = '#FF4600'
flare = '#FF6E33'
ember = '#8F2400'
burn = '#C43300'
action = '#D83B00'
midnight_ink = '#0B1633'
deep_navy = '#17223A'
blackout = '#050A1C'
midnight900 = '#070D22'
midnight_text2 = '#AEB6C6'
midnight_text3 = '#8A93A6'
midnight_text4 = '#5F6B85'
cobalt = '#1F4FFF'
azure = '#3D8BFF'
mist = '#EAF6FF'
slate = '#5A6072'
fog = '#D7DBE4'
paper = '#F4F6FA'
white = '#FFFFFF'

SCHEMES = {
    'dark': {
        'type': 'dark',
        'bg': blackout, 'chrome': midnight900, 'raised': deep_navy, 'highlight': midnight_ink,
        'fg': '#D0D3E2', 'fg_strong': white, 'fg_muted': midnight_text2, 'fg_faint': midnight_text4,
        'border': '#FFFFFF16', 'focus': azure, 'accent': signal, 'button': action,
        'success': '#4ADE80', 'warning': '#FCD34D', 'error': '#FF7A7F', 'info': azure,
        'syntax': {
            'comment': midnight_text3, 'keyword': signal, 'string': '#4ADE80', 'number': '#FF7A7F',
            'function': azure, 'type': '#FCD34D', 'variable': '#D0D3E2', 'property': mist,
            'operator': midnight_text2, 'tag': flare, 'attribute': '#FCD34D', 'regex': '#FCD34D',
        },
    },
    'light': {
        'type': 'light',
        'bg': white, 'chrome': paper, 'raised': white, 'highlight': mist,
        'fg': midnight_ink, 'fg_strong': midnight_ink, 'fg_muted': slate, 'fg_faint': '#8A93A6',
        'border': fog, 'focus': cobalt, 'accent': burn, 'button': action,
        'success': '#15803D', 'warning': '#8A5A00', 'error': '#B42318', 'info': cobalt,
        'syntax': {
            'comment': slate, 'keyword': burn, 'string': '#15803D', 'number': ember,
            'function': cobalt, 'type': '#8A5A00', 'variable': midnight_ink, 'property': deep_navy,
            'operator': slate, 'tag': burn, 'attribute': '#8A5A00', 'regex': '#8A5A00',
        },
    },
}


def workbench(c):
    accent_alpha = lambda a: c['accent'] + a
    return {
        'focusBorder': c['focus'],
        'foreground': c['fg'],
        'descriptionForeground': c['fg_muted'],
        'errorForeground': c['error'],
        'icon.foreground': c['fg_muted'],
        'widget.border': c['border'],
        'selection.background': accent_alpha('40'),
        'textLink.foreground': c['focus'],
        'textLink.activeForeground': c['accent'],

        'titleBar.activeBackground': c['chrome'],
        'titleBar.activeForeground': c['fg_strong'],
        'titleBar.inactiveBackground': c['chrome'],
        'titleBar.inactiveForeground': c['fg_faint'],
        'titleBar.border': c['border'],

        'activityBar.background': c['chrome'],
        'activityBar.foreground': c['fg_strong'],
        'activityBar.inactiveForeground': c['fg_faint'],
        'activityBar.border': c['border'],
        'activityBar.activeBorder': c['accent'],
        'activityBarBadge.background': signal,
        'activityBarBadge.foreground': white,

        'sideBar.background': c['chrome'],
        'sideBar.foreground': c['fg'],
        'sideBar.border': c['border'],
        'sideBarTitle.foreground': c['fg_strong'],
        'sideBarSectionHeader.background': c['chrome'],
        'sideBarSectionHeader.foreground': c['fg_strong'],
        'sideBarSectionHeader.border': c['border'],

        'list.activeSelectionBackground': accent_alpha('26'),
        'list.activeSelectionForeground': c['fg_strong'],
        'list.inactiveSelectionBackground': c['highlight'],
        'list.hoverBackground': c['highlight'],
        'list.focusOutline': c['focus'],
        'list.highlightForeground': c['accent'],
        'list.errorForeground': c['error'],
        'list.warningForeground': c['warning'],

        'editorGroupHeader.tabsBackground': c['chrome'],
        'editorGroupHeader.tabsBorder': c['border'],
        'editorGroup.border': c['border'],
        'tab.activeBackground': c['bg'],
        'tab.activeForeground': c['fg_strong'],
        'tab.activeBorderTop': c['accent'],
        'tab.inactiveBackground': c['chrome'],
        'tab.inactiveForeground': c['fg_faint'],
        'tab.border': c['border'],

        'editor.background': c['bg'],
        'editor.foreground': c['fg'],
        'editorCursor.foreground': signal,
        'editor.lineHighlightBackground': c['highlight'] + ('99' if c is SCHEMES['dark'] else ''),
        'editor.lineHighlightBorder': '#00000000',
        'editor.selectionBackground': accent_alpha('38'),
        'editor.inactiveSelectionBackground': accent_alpha('1F'),
        'editor.selectionHighlightBackground': accent_alpha('1A'),
        'editor.wordHighlightBackground': c['focus'] + '26',
        'editor.findMatchBackground': '#F5B30066',
        'editor.findMatchHighlightBackground': '#F5B30033',
        'editorLineNumber.foreground': c['fg_faint'],
        'editorLineNumber.activeForeground': c['fg_strong'],
        'editorIndentGuide.background1': c['border'],
        'editorIndentGuide.activeBackground1': c['fg_faint'],
        'editorWhitespace.foreground': c['border'],
        'editorBracketMatch.background': c['focus'] + '26',
        'editorBracketMatch.border': c['focus'],
        'editorError.foreground': c['error'],
        'editorWarning.foreground': c['warning'],
        'editorInfo.foreground': c['info'],
        'editorGutter.addedBackground': c['success'],
        'editorGutter.modifiedBackground': c['focus'],
        'editorGutter.deletedBackground': c['error'],
        'editorWidget.background': c['raised'],
        'editorWidget.border': c['border'],
        'editorSuggestWidget.background': c['raised'],
        'editorSuggestWidget.selectedBackground': accent_alpha('26'),
        'editorSuggestWidget.highlightForeground': c['accent'],
        'editorHoverWidget.background': c['raised'],
        'editorHoverWidget.border': c['border'],

        'panel.background': c['chrome'],
        'panel.border': c['border'],
        'panelTitle.activeForeground': c['fg_strong'],
        'panelTitle.activeBorder': c['accent'],
        'panelTitle.inactiveForeground': c['fg_faint'],
        'terminal.background': c['chrome'],
        'terminal.foreground': c['fg'],
        'terminalCursor.foreground': signal,

        'statusBar.background': c['chrome'],
        'statusBar.foreground': c['fg_muted'],
        'statusBar.border': c['border'],
        'statusBar.debuggingBackground': action,
        'statusBar.debuggingForeground': white,
        'statusBar.noFolderBackground': c['chrome'],
        'statusBarItem.remoteBackground': action,
        'statusBarItem.remoteForeground': white,

        'button.background': c['button'],
        'button.foreground': white,
        'button.hoverBackground': burn,
        'button.secondaryBackground': c['highlight'],
        'button.secondaryForeground': c['fg_strong'],
        'badge.background': signal,
        'badge.foreground': white,
        'progressBar.background': signal,

        'input.background': c['bg'],
        'input.foreground': c['fg'],
        'input.border': c['border'],
        'input.placeholderForeground': c['fg_faint'],
        'inputOption.activeBorder': c['focus'],
        'dropdown.background': c['raised'],
        'dropdown.border': c['border'],
        'checkbox.background': c['bg'],
        'checkbox.border': c['border'],

        'quickInput.background': c['raised'],
        'quickInputList.focusBackground': accent_alpha('26'),
        'menu.background': c['raised'],
        'menu.selectionBackground': accent_alpha('26'),
        'menu.border': c['border'],
        'notifications.background': c['raised'],
        'notifications.border': c['border'],

        'gitDecoration.addedResourceForeground': c['success'],
        'gitDecoration.untrackedResourceForeground': c['success'],
        'gitDecoration.modifiedResourceForeground': c['warning'],
        'gitDecoration.deletedResourceForeground': c['error'],
        'gitDecoration.conflictingResourceForeground': c['accent'],
        'gitDecoration.ignoredResourceForeground': c['fg_faint'],

        'scrollbarSlider.background': c['fg_faint'] + '33',
        'scrollbarSlider.hoverBackground': c['fg_faint'] + '55',
        'scrollbarSlider.activeBackground': c['fg_faint'] + '77',
    }


def token_colors(s):
    rule = lambda scope, color, style=None: {
        'scope': scope, 'settings': {'foreground': color, **({'fontStyle': style} if style else {})},
    }
    return [
        rule(['comment', 'punctuation.definition.comment'], s['comment'], 'italic'),
        rule(['keyword', 'storage', 'storage.type', 'keyword.control'], s['keyword']),
        rule(['keyword.operator', 'punctuation'], s['operator']),
        rule(['string', 'string.quoted', 'string.template'], s['string']),
        rule(['string.regexp', 'constant.character.escape'], s['regex']),
        rule(['constant.numeric', 'constant.language', 'constant.other', 'support.constant'], s['number']),
        rule(['entity.name.function', 'support.function', 'meta.function-call'], s['function']),
        rule(['entity.name.type', 'entity.name.class', 'support.type', 'support.class',
              'entity.other.inherited-class', 'storage.type.java', 'entity.name.type.annotation'], s['type']),
        rule(['variable', 'variable.parameter'], s['variable']),
        rule(['variable.other.property', 'support.type.property-name', 'meta.object-literal.key'], s['property']),
        rule(['entity.name.tag'], s['tag']),
        rule(['entity.other.attribute-name'], s['attribute']),
        rule(['markup.heading'], s['keyword'], 'bold'),
        rule(['markup.bold'], None, 'bold'),
        rule(['markup.italic'], None, 'italic'),
        rule(['markup.inline.raw', 'markup.fenced_code'], s['string']),
        rule(['markup.underline.link'], s['function']),
        rule(['invalid'], s['number']),
    ]


def semantic_colors(s):
    return {
        'namespace': s['type'],
        'class': s['type'], 'interface': s['type'], 'enum': s['type'], 'type': s['type'],
        'typeParameter': s['type'],
        'function': s['function'], 'method': s['function'],
        'property': s['property'], 'enumMember': s['number'],
        'parameter': s['variable'], 'variable': s['variable'],
        'variable.readonly': s['variable'],
        'decorator': s['type'],
    }


def main():
    out = Path(__file__).parent / 'themes'
    out.mkdir(exist_ok=True)
    for name, c in SCHEMES.items():
        theme = {
            'name': f'Oxygen {name.capitalize()}',
            'type': c['type'],
            'semanticHighlighting': True,
            'colors': workbench(c),
            'tokenColors': [r for r in token_colors(c['syntax']) if r['settings'].get('foreground') or
                            r['settings'].get('fontStyle')],
            'semanticTokenColors': semantic_colors(c['syntax']),
        }
        for r in theme['tokenColors']:
            if r['settings'].get('foreground') is None:
                r['settings'].pop('foreground', None)
        path = out / f'oxygen-{name}-color-theme.json'
        path.write_text(json.dumps(theme, indent=2) + '\n')
        print('wrote', path)


if __name__ == '__main__':
    main()
