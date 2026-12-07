
def options(opt):
    opt.load('compiler_c')

def configure(conf):
    print(conf.env.CC)
    print(conf.env.CFLAGS)
    print(conf.env.LINKFLAGS)
    print(conf.env.CCLNK_TGT_F)
    conf.load('compiler_c')

def build(bld):
   pass