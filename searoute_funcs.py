"""مولّد تلقائياً — مكتبة searoute لـ APL.

مكتبة searoute للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية searoute، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEAROUTE_FUNCS = {
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور": "searoute.classes.area_feature.AreaFeature",
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور_إنشاء": "searoute.classes.area_feature.AreaFeature.create",
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور_ديستانك": "searoute.classes.area_feature.AreaFeature.distance",
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور_كالكولات_جيوميتري_اري": "searoute.classes.area_feature.AreaFeature.calculate_geometry_area",
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور_نورم_بريفيريد_بورتس": "searoute.classes.area_feature.AreaFeature.norm_preferred_ports",
    "سيراوت_كلاسيس_اري_فيتور_اري_فيتور_يحتوي": "searoute.classes.area_feature.AreaFeature.contains",
    "سيراوت_كلاسيس_باساجيس_باساج": "searoute.classes.passages.Passage",
    "سيراوت_كلاسيس_باساجيس_باساج_صفّي_فاليد_باساجيس": "searoute.classes.passages.Passage.filter_valid_passages",
    "سيراوت_كلاسيس_باساجيس_باساج_فاليد_باساجيس": "searoute.classes.passages.Passage.valid_passages",
    "سيراوت_كلاسيس_بورتس_بروبس_بورت_بروبس": "searoute.classes.ports_props.PortProps",
    "سيراوت_كلاسيس_بورتس_بورتس": "searoute.classes.ports.Ports",
    "سيراوت_كلاسيس_بورتس_بورتس_أضف_نود": "searoute.classes.ports.Ports.add_node",
    "سيراوت_كلاسيس_بورتس_بورتس_أضف_نوديس_فروم_قائمة": "searoute.classes.ports.Ports.add_nodes_from_list",
    "سيراوت_كلاسيس_بورتس_بورتس_أضف_يدجيس_فروم_قائمة": "searoute.classes.ports.Ports.add_edges_from_list",
    "سيراوت_كلاسيس_بورتس_بورتس_جلب_بريفيريد_بورتس": "searoute.classes.ports.Ports.get_preferred_ports",
    "سيراوت_كلاسيس_بورتس_بورتس_جلب_سيليكتيد_بورت_ماتريكس": "searoute.classes.ports.Ports.get_selected_port_matrix",
    "سيراوت_كلاسيس_بورتس_بورتس_حدّث_كدتري": "searoute.classes.ports.Ports.update_kdtree",
    "سيراوت_كلاسيس_بورتس_بورتس_حمّل_جيوجسون": "searoute.classes.ports.Ports.load_geojson",
    "سيراوت_كلاسيس_بورتس_بورتس_سوبجراف": "searoute.classes.ports.Ports.subgraph",
    "سيراوت_كلاسيس_بورتس_بورتس_صفّي_فقط_تيرمينالس": "searoute.classes.ports.Ports.filter_only_terminals",
    "سيراوت_كلاسيس_بورتس_بورتس_فروم_جيوجسون": "searoute.classes.ports.Ports.from_geojson",
    "سيراوت_كلاسيس_بورتس_بورتس_كويري": "searoute.classes.ports.Ports.query",
    "سيراوت_كلاسيس_كدتري_KD_تري": "searoute.classes.kdtree.KDTree",
    "سيراوت_كلاسيس_كدتري_KD_تري_أضف_بوينت": "searoute.classes.kdtree.KDTree.add_point",
    "سيراوت_كلاسيس_كدتري_KD_تري_كويري": "searoute.classes.kdtree.KDTree.query",
    "سيراوت_كلاسيس_كدتري_KD_نود": "searoute.classes.kdtree.KDNode",
    "سيراوت_كلاسيس_كور_جراف": "searoute.classes.core.Graph",
    "سيراوت_كلاسيس_كور_جراف_أساس_ميتا": "searoute.classes.core.GraphBaseMeta",
    "سيراوت_كلاسيس_كور_جراف_نكس_استار_مسار": "searoute.classes.core.graph_nx.astar_path",
    "سيراوت_كلاسيس_كور_جراف_نكس_بيديريكتيونال_ديجكسترا": "searoute.classes.core.graph_nx.bidirectional_dijkstra",
    "سيراوت_كلاسيس_كور_جراف_نكس_جراف_نكس": "searoute.classes.core.graph_nx.GraphNx",
    "سيراوت_كلاسيس_مارنيت_مارنيت": "searoute.classes.marnet.Marnet",
    "سيراوت_كلاسيس_مارنيت_مارنيت_أضف_نود": "searoute.classes.marnet.Marnet.add_node",
    "سيراوت_كلاسيس_مارنيت_مارنيت_أضف_نوديس_فروم_قائمة": "searoute.classes.marnet.Marnet.add_nodes_from_list",
    "سيراوت_كلاسيس_مارنيت_مارنيت_أضف_يدج": "searoute.classes.marnet.Marnet.add_edge",
    "سيراوت_كلاسيس_مارنيت_مارنيت_أضف_يدجيس_فروم_قائمة": "searoute.classes.marnet.Marnet.add_edges_from_list",
    "سيراوت_كلاسيس_مارنيت_مارنيت_الأقصر_مسار": "searoute.classes.marnet.Marnet.shortest_path",
    "سيراوت_كلاسيس_مارنيت_مارنيت_حدّث_كدتري": "searoute.classes.marnet.Marnet.update_kdtree",
    "سيراوت_كلاسيس_مارنيت_مارنيت_حمّل_جيوجسون": "searoute.classes.marnet.Marnet.load_geojson",
    "سيراوت_كلاسيس_مارنيت_مارنيت_سوبجراف": "searoute.classes.marnet.Marnet.subgraph",
    "سيراوت_كلاسيس_مارنيت_مارنيت_فروم_جيوجسون": "searoute.classes.marnet.Marnet.from_geojson",
    "سيراوت_كلاسيس_مارنيت_مارنيت_كويري": "searoute.classes.marnet.Marnet.query",
    "سيراوت_كلاسيس_مارنيت_مارنيت_يدج_سوبجراف": "searoute.classes.marnet.Marnet.edge_subgraph",
    "سيراوت_وتيلس_إلى_نوديس_يدجيس_ضبط": "searoute.utils.to_nodes_edges_set",
    "سيراوت_وتيلس_إلى_نوديس_يدجيس_قائمة": "searoute.utils.to_nodes_edges_list",
    "سيراوت_وتيلس_بروسيس_راوت": "searoute.utils.process_route",
    "سيراوت_وتيلس_بنبولي": "searoute.utils.pnpoly",
    "سيراوت_وتيلس_جد_لويست_مفتاح": "searoute.utils.find_lowest_key",
    "سيراوت_وتيلس_جلب_دوراتيون": "searoute.utils.get_duration",
    "سيراوت_وتيلس_جلب_فريد_رقم": "searoute.utils.get_unique_number",
    "سيراوت_وتيلس_حمّل_فروم_جيوجسون": "searoute.utils.load_from_geojson",
    "سيراوت_وتيلس_ديستانك": "searoute.utils.distance",
    "سيراوت_وتيلس_ديستانك_طول": "searoute.utils.distance_length",
    "سيراوت_وتيلس_ريس_وارن_نو_مسار": "searoute.utils.raise_warn_no_path",
    "سيراوت_وتيلس_سبيد_كويف": "searoute.utils.speed_coef",
    "سيراوت_وتيلس_فاليدات_لون_لات": "searoute.utils.validate_lon_lat",
    "سيراوت_وتيلس_فروم_نوديس_يدجيس_ضبط": "searoute.utils.from_nodes_edges_set",
    "سيراوت_وتيلس_فروم_نوديس_يدجيس_قائمة": "searoute.utils.from_nodes_edges_list",
    "سيراوت_وتيلس_نورماليز_لونجيتود": "searoute.utils.normalize_longitude",
    "سيراوت_وتيلس_نورماليز_لينيسترينج": "searoute.utils.normalize_linestring",
    "سيراوت_وتيلس_نيريست_نود": "searoute.utils.nearest_node",
}

SEAROUTE_CONSTS = {
}

IMPORT_MODULES = ['searoute', 'searoute.classes.area_feature', 'searoute.classes.core', 'searoute.classes.core.graph_nx', 'searoute.classes.kdtree', 'searoute.classes.marnet', 'searoute.classes.passages', 'searoute.classes.ports', 'searoute.classes.ports_props', 'searoute.searoute', 'searoute.utils']
IMPORT_CHECK = r"(?<![\w.])(?:searoute)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEAROUTE_HELP = [
    "# searoute - مكتبة searoute للغة APL",
]

_SEAROUTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _searoute_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEAROUTE_CONSTS:
        return SEAROUTE_CONSTS[word]
    if word in SEAROUTE_FUNCS:
        return SEAROUTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEAROUTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEAROUTE_TOKEN.sub(_searoute_replace, text)
