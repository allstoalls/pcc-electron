"""Project a Darwin BrowserWindow into the native document host's options."""


def darwin_document(options):
    """Map the supported transparent full-content window subset explicitly."""
    keys = {'width', 'height', 'minWidth', 'minHeight', 'resizable', 'maximizable',
            'fullscreenable', 'show', 'center', 'useContentSize', 'titleBarStyle',
            'trafficLightPosition', 'vibrancy', 'visualEffectState', 'backgroundColor',
            'acceptFirstMouse'}
    if set(options) - keys:
        raise ValueError('Unsupported window option')

    def flag(key, default):
        value = options.get(key, default)
        if type(value) is not bool:
            raise ValueError('Expected boolean ' + key)
        return value

    def dimension(value, low):
        if type(value) is not int or not low <= value <= 8192:
            raise ValueError('Invalid window dimension')
        return value

    position = options['trafficLightPosition']
    if (options['titleBarStyle'] not in ('hidden', 'hiddenInset')
            or options['backgroundColor'] != '#00000000'
            or options.get('visualEffectState') not in ('active', 'inactive', 'followWindow')
            or options['vibrancy'] not in ('sidebar', 'menu')
            or set(position) != {'x', 'y'} or not flag('center', True)):
        raise ValueError('Unsupported native window configuration')
    # A full-size content view has no separate title bar height to add.
    flag('useContentSize', False)
    width = dimension(options['width'], 1)
    height = dimension(options['height'], 1)
    minimum = [dimension(options.get(key, 0), 0) for key in ('minWidth', 'minHeight')]
    origin = [dimension(position[axis], 0) for axis in ('x', 'y')]
    if minimum[0] > width or minimum[1] > height or origin[0] >= width or origin[1] >= height:
        raise ValueError('Inconsistent initial window size')
    return dict(width=width, height=height, window=dict(
        full_content=True, controls_origin=origin, minimum=minimum,
        material=options['vibrancy'], effect=options['visualEffectState'],
        resize=flag('resizable', True), zoom=flag('maximizable', True),
        fullscreen=flag('fullscreenable', True), first_mouse=flag('acceptFirstMouse', False),
        show_on_frame=not flag('show', True)))
