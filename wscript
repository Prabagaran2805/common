
def options(opt):
    opt.load('compiler_c')

def configure(conf):
    conf.load('compiler_c')
    print(conf.env.CC)
    print(conf.env.CFLAGS)
    print(conf.env.LINKFLAGS)
    print(conf.env.CCLNK_TGT_F)
def build(bld):
   pass