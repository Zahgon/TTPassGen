from __future__ import print_function
import sys
import click
import re
import itertools
import time
import os
import math
import functools
from multiprocessing import Array
from multiprocessing import Process
from multiprocessing import freeze_support
import threading
from tqdm import tqdm
from collections import OrderedDict
import uuid
_MODES = OrderedDict([(0, 'combination rule mode')])
_BUILT_IN_CHAR_ARRAY = OrderedDict([('?l', 'abcdefghijklmnopqrstuvwxyz'), ('?u', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), ('?d', '0123456789'), ('?s', '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'), ('?a', 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'), ('?q', ']')])
_REPEAT_MODES = OrderedDict([('?', '0 or 1 repetitions'), ('*', '0 or more repetitions')])
_PART_DICT_NAME_FORMAT = '%s.%d'

class CharArrayRule:

    def __init__(self, raw_rule, min_length, max_length, char_array, repeat_mode):
        pass

class DictRule:

    def __init__(self, raw_rule, dict_index, dict_path):
        pass

class StringArrayRule:

    def __init__(self, raw_rule, min_repeat, max_repeat, string_array, repeat_mode):
        pass

class WordProductor:

    def __init__(self, count_list, size_list, productors):
        pass

    @classmethod
    def prod(cls, iterable):
        pass

    def total_count(self):
        pass

    def total_size(self, sep=os.linesep):
        pass

def pretty_size(size_bytes):
    pass

def format_dict(d):
    pass

def get_expanded_char_array(char_array):
    pass

def echo(msg):
    pass

def echo_tips(var_name):
    pass

def get_char_array_rule_data_size(rule):
    pass

def get_string_array_rule_data_size(rule):
    pass

def get_dict_rule_data_size(rule, inencoding):
    pass

def char_array_word_productor_wrapper(func):
    pass

@char_array_word_productor_wrapper
def char_array_word_productor(repeat_mode, expanded_char_array, length):
    pass

@char_array_word_productor_wrapper
def string_array_word_productor(repeat_mode, string_array, repeat_count):
    pass

def large_dict_word_productor(rule, inencoding):
    pass

def normal_dict_word_productor(rule, inencoding):
    pass

def generate_dict_by_rule(mode, dictlist, rule, dict_cache, global_repeat_mode, part_size, append_mode, separator, debug_mode, inencoding, outencoding, output):
    pass

def extract_rules(dictList, rule, global_repeat_mode):
    pass

def generate_words_productor(rules, dict_cache_limit, inencoding):
    pass

def product_rule_words(result, rules, dict_cache_limit, part_size, append_mode, separator, inencoding, outencoding, output):
    pass

@click.command()
@click.option('--mode', '-m', show_default=True, default=0, type=click.INT, help='generation mode:\n\n' + format_dict(_MODES))
@click.option('--dictlist', '-d', type=click.STRING, help='read wordlist from the file, multi files should by seperated by comma.')
@click.option('--rule', '-r', type=click.STRING, show_default=True, default='', help='define word format, $0 means refer first file in dictlist option, some built-in char_arrays:\n\n' + format_dict(_BUILT_IN_CHAR_ARRAY) + '\n\nexample: [?dA]{1:2}$0\nview github *Examples* section for more information.')
@click.option('--dict_cache', '-c', type=click.INT, show_default=True, default=500, help="each element in 'dictlist' option represents a dict file path, this option define" + ' the maximum amount of memory(MB) that can be used when reading their contents,' + 'increasing this value when the file is large may increase the build speed.')
@click.option('--global_repeat_mode', '-g', show_default=True, default='?', type=click.STRING, help='global repeat mode, the value is used when the repeat mode of rule is not specified:\n\n' + format_dict(_REPEAT_MODES))
@click.option('--part_size', '-p', type=click.INT, default=0, show_default=True, help='when result data is huge, split package size(MB) will be applied, 0 is unlimited.')
@click.option('--append_mode', '-a', type=click.INT, default=0, show_default=True, help='whether append content to OUTPUT or not.')
@click.option('--separator', '-s', type=click.STRING, default='', show_default=True, help='word separator for output file, by default, Mac/Linudx: \n, Windows: \r\n')
@click.option('--debug_mode', type=click.INT, default=0, show_default=True, help='set 1 for debug code, only for developer.')
@click.option('--inencoding', type=click.STRING, default=None, show_default=True, help='dict file encoding.')
@click.option('--outencoding', type=click.STRING, default='utf-8', show_default=True, help='output file encoding.')
@click.argument('output', type=click.Path())
def cli(mode, dictlist, rule, dict_cache, global_repeat_mode, part_size, append_mode, separator, debug_mode, inencoding, outencoding, output):
    pass
if __name__ == '__main__':
    freeze_support()
    cli()