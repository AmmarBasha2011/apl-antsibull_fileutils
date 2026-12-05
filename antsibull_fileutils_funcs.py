"""مولّد تلقائياً — مكتبة antsibull_fileutils لـ APL.

مكتبة antsibull_fileutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antsibull_fileutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTSIBULL_FILEUTILS_FUNCS = {
    "انتسيبول_فيليوتيلس_تيمبفيل_انسيبل_تيمبوراري_ديريكتوري": "antsibull_fileutils.tempfile.AnsibleTemporaryDirectory",
    "انتسيبول_فيليوتيلس_تيمبفيل_انسيبل_مكدتيمب": "antsibull_fileutils.tempfile.ansible_mkdtemp",
    "انتسيبول_فيليوتيلس_تيمبفيل_تيمبوراري_ديريكتوري_هيلبير": "antsibull_fileutils.tempfile.TemporaryDirectoryHelper",
    "انتسيبول_فيليوتيلس_تيمبفيل_تيمبوراري_ديريكتوري_هيلبير_كلينوب": "antsibull_fileutils.tempfile.TemporaryDirectoryHelper.cleanup",
    "انتسيبول_فيليوتيلس_تيمبفيل_جد_تيمبدير": "antsibull_fileutils.tempfile.find_tempdir",
    "انتسيبول_فيليوتيلس_تيمبفيل_هل_اكسيبتابل_تيمبدير": "antsibull_fileutils.tempfile.is_acceptable_tempdir",
    "انتسيبول_فيليوتيلس_فكس_ديتيكت_فكس": "antsibull_fileutils.vcs.detect_vcs",
    "انتسيبول_فيليوتيلس_فكس_قائمة_جيت_فيليس": "antsibull_fileutils.vcs.list_git_files",
    "انتسيبول_فيليوتيلس_كوبير_جيت_كوبير": "antsibull_fileutils.copier.GitCopier",
    "انتسيبول_فيليوتيلس_كوبير_جيت_كوبير_انسخ": "antsibull_fileutils.copier.GitCopier.copy",
    "انتسيبول_فيليوتيلس_كوبير_كوبير": "antsibull_fileutils.copier.Copier",
    "انتسيبول_فيليوتيلس_كوبير_كوبير_انسخ": "antsibull_fileutils.copier.Copier.copy",
    "انتسيبول_فيليوتيلس_كوبير_كوبير_خطأ": "antsibull_fileutils.copier.CopierError",
    "انتسيبول_فيليوتيلس_كوبير_كوليكتيون_كوبير": "antsibull_fileutils.copier.CollectionCopier",
    "انتسيبول_فيليوتيلس_هاشينج_فيريفي_ا_هاش": "antsibull_fileutils.hashing.verify_a_hash",
    "انتسيبول_فيليوتيلس_هاشينج_فيريفي_هاش": "antsibull_fileutils.hashing.verify_hash",
    "انتسيبول_فيليوتيلس_يامل_حمّل_يامل_بايتات": "antsibull_fileutils.yaml.load_yaml_bytes",
    "انتسيبول_فيليوتيلس_يامل_حمّل_يامل_ملف": "antsibull_fileutils.yaml.load_yaml_file",
    "انتسيبول_فيليوتيلس_يامل_ستور_يامل_تدفق": "antsibull_fileutils.yaml.store_yaml_stream",
    "انتسيبول_فيليوتيلس_يامل_ستور_يامل_ملف": "antsibull_fileutils.yaml.store_yaml_file",
    "انتسيبول_فيليوتيلس_يو_اقرأ_ملف": "antsibull_fileutils.io.read_file",
    "انتسيبول_فيليوتيلس_يو_اكتب_ملف": "antsibull_fileutils.io.write_file",
    "انتسيبول_فيليوتيلس_يو_انسخ_ملف": "antsibull_fileutils.io.copy_file",
}

ANTSIBULL_FILEUTILS_CONSTS = {
}

IMPORT_MODULES = ['antsibull_fileutils', 'antsibull_fileutils.copier', 'antsibull_fileutils.hashing', 'antsibull_fileutils.io', 'antsibull_fileutils.tempfile', 'antsibull_fileutils.vcs', 'antsibull_fileutils.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:antsibull_fileutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTSIBULL_FILEUTILS_HELP = [
    "# antsibull_fileutils - مكتبة antsibull_fileutils للغة APL",
]

_ANTSIBULL_FILEUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antsibull_fileutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTSIBULL_FILEUTILS_CONSTS:
        return ANTSIBULL_FILEUTILS_CONSTS[word]
    if word in ANTSIBULL_FILEUTILS_FUNCS:
        return ANTSIBULL_FILEUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTSIBULL_FILEUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTSIBULL_FILEUTILS_TOKEN.sub(_antsibull_fileutils_replace, text)
