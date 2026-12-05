
def options(opt):
    opt.load('compiler_c')

def configure(conf):
    conf.find_program('arm-none-none-eabi',var = 'CC',mandatory=True)
    conf.load('gcc')

def build(bld):
   pass