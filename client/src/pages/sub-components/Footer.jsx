import React from "react";
import { ArrowUp, ArrowUpRight } from "lucide-react";
import { FaGithub, FaLinkedin } from "react-icons/fa";

const Footer = () => {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };
    

  return (
    <footer className="w-full mt-16 overflow-hidden bg-black text-white">

      {/* Footer Information */}
      <div className="max-w-7xl mx-auto px-6 sm:px-10 lg:px-16 pt-12 pb-8">

        <div className="grid grid-cols-1 md:grid-cols-3 gap-10">

          {/* Brand */}
          <div>
            <h2 className="text-3xl font-bold tracking-tight">
              Yash
            </h2>
            <p className="mt-4 text-sm text-neutral-400 leading-7 max-w-xs">
              Python Developer & Full-Stack Developer.
              Building modern applications and meaningful digital experiences.
            </p>
          </div>

          {/* Navigation */}
          <div>
            <p className="text-neutral-400 text-sm mb-5">Explore</p>

            <div className="grid grid-cols-2 gap-y-4 text-sm">
              {[
                ["About", "about"],
                ["Skills", "skills"],
                ["Projects", "projects"],
                ["Experience", "timeline"],
                ["Contact", "contact"],
              ].map(([label, id]) => (
                <a
                  key={id}
                  href={`#${id}`}
                  className="w-fit hover:text-neutral-400 transition-colors"
                >
                  {label}
                </a>
              ))}
            </div>
          </div>

          {/* Contact */}
          <div>
            <p className="text-neutral-400 text-sm mb-5">Get in touch</p>

            <a
              href="mailto:vyash5491@gmail.com"
              className="inline-flex items-center gap-2 text-sm hover:text-neutral-400 transition-colors"
            >
              vyash5491@gmail.com
              <ArrowUpRight size={16} />
            </a>

            <div className="flex items-center gap-5 mt-7">
              <a
                href="https://github.com/YashVerma-stack"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="GitHub"
                className="hover:text-neutral-400 transition-colors"
              >
                <FaGithub size={21} />
              </a>

              <a
                href="https://www.linkedin.com/in/yash1verma/"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="LinkedIn"
                className="hover:text-neutral-400 transition-colors"
              >
                <FaLinkedin size={21} />
              </a>
            </div>
          </div>
        </div>

        {/* Copyright */}
        <div className="mt-10 text-xs text-neutral-500">
          © {new Date().getFullYear()} Yash. All rights reserved.
        </div>

        {/* Closing Heading */}
        <div className="flex justify-between items-center gap-4 mt-12">
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-semibold tracking-tight">
            See you around.
          </h2>

          <button
            onClick={scrollToTop}
            className="flex items-center gap-2 text-sm hover:text-neutral-400 transition-colors"
          >
            Back to top
            <ArrowUp size={19} />
          </button>
        </div>
      </div>

    

      {/* Bottom Caption */}
      <div className="bg-black text-neutral-400 px-6 sm:px-10 lg:px-16 py-6">
        <div className="max-w-7xl mx-auto flex justify-between items-center gap-4">
          

          <p className="text-xs">
            Made with passion.
          </p>
        </div>
      </div>

    </footer>
  );
};

export default Footer;
